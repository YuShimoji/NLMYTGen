# Catalog 契約と読み取り専用検証

Catalog 全体は設計提案であり、人間による運用上の採用はない。今回の実装範囲は P0（型契約・ローダー・検証・開発用入口）だけである。運用 Catalog、既定の保存先、台本、素材、演出値は作成しない。production（`.ymmp` 出力）への反映、GUI 接続、現行基準の gate 変更はない。

## 正本と入口

- 実行時の型・kind 定義: `src/contracts/catalog.py`。
- 読み取り専用検証: `src/pipeline/catalog_validate.py`。
- 外部エディタ向け構造の鏡: `schemas/catalog_v1/catalog_manifest.schema.json`。新しい依存は追加せず、実行時は Python で検証する。
- 開発用入口: `scripts/validate_catalog.py <root> [--selection FILE] --format json`。標準出力は `dataclasses.asdict(CatalogValidationResult)` 相当の JSON、error 診断があれば終了コード 1。Selection の読込失敗も JSON 診断で返す。

```python
validate_catalog(
    root: Path,
    selection: Selection | Mapping | None = None,
    *,
    capability_routes: Mapping[str, str] | None = None,
    check_assets: bool = True,
) -> CatalogValidationResult
```

検証はファイルを作成・変更しない。データ不正は `Diagnostic` で返す。独立したエントリの検証は継続し、失敗は当該エントリとその依存に限定する。

## データ境界

`<root>/catalog.json` は `nlmytgen.catalog_manifest.v1`。`CatalogManifest` は catalog の ID・版・表示名、entries、任意の default_selection と annotations を持つ。各 entry は kind・ID・版・status・表示名、payload、provenance、任意の requires・constraints・annotations を持つ。未知の項目は全階層で拒否する。annotations は最大 32 件、値は最大 2000 文字の文字列メモで、動作には使わない。

ID は `^[a-z0-9][a-z0-9_-]{0,63}$`、版は `^[0-9A-Za-z][0-9A-Za-z._-]{0,63}$`。版は一致比較だけで、SemVer や範囲指定の意味を持たない。`(kind, id, version)` の重複はエラー。別版の共存を許すが、版なし参照が複数版に合う場合は曖昧として拒否する。

kind は `KIND_SPECS` の閉じた集合。JSON は bg_map、face_map、face_map_bundle、slot_map、overlay_map、se_map、motion_map、tachie_motion_map、transition_map、bg_anim_map、group_motion_map、skit_group_registry。YMM4 ファイルは ymm4_template_source と palette_ymmp。adapter 引数と label section の対応も `KIND_SPECS` が所有する。

payload は locator、base（catalog_root / absolute）、format、任意の sha256 を持つ。catalog_root 相対参照は root の外へ出られない。manifest_sha256 と payload_sha256 は読み込んだファイルのバイト列の SHA であり、JSON の整形差も区別する。選択 lock の正規化だけに既存 `factory_contract_v2.sha256_json` を再利用する。provenance の origin / origin_note は必須で、権利判断や出所を推測で埋めない。任意項目の省略は「指定なし」で、ペイロード中の null の意味は変更しない。

入力 JSON では任意項目を省略し、null を代わりに置かない。型付き dataclass はその省略を None で表す。`asdict` は結果 JSON の形式であり、任意 None を含んだ manifest の無変換シリアライズ仕様ではない。

requires は kind が許可する参照だけを解決し、版一致、曖昧さ、循環、依存先の失敗を調べる。制約は JSON Pointer（`*` は一階層）に対する number_range / one_of で、値の既定やペイロードの合成・継承は追加しない。

Selection は `nlmytgen.catalog_selection.v1`。各 item は ref と adhoc_locator の片方だけを持ち、kind ごとに 1 件。明示 Selection がない場合に default_selection を適用しない。default_selection は将来 GUI の初期表示だけに用いる提案である。retired entry は警告付きで再現用に選択可能。adhoc は警告付きで明示したファイルを検証し、Catalog に登録しない。

## 検証段階と出力

`phases` は schema → identity → payload → reference → constraint → asset → selection → capability → coverage の順で結果を分ける。値は passed / failed / not_run。発見・JSON 読込は schema 段階に含む。構文通過から参照・素材・Adapter 能力の通過を推定しない。

ペイロードの形は既存 CLI `_load_*` の規則を写した軽い検査で、CLI ローダーの代替ではない。未置換記法 `__[A-Z0-9_]+__` を検出する。素材は bg_map の値、overlay_map / se_map の path、face_map の各パーツ、face_map_bundle の bodies.*.face_map から抽出する。present / not_found / unreadable / skipped を区別し、unreadable と skipped を不存在と表現しない。`check_assets=False` は素材検査を省略する。

能力検査は呼出側が `adapter_param → support level` の capability_routes を渡した場合だけ行う。未指定や不明な route は not_run として扱い、未確認の能力を推測しない。template_catalog_only / probe_only は CAPABILITY_LIMITED 警告と not_run を返し、直接適用が実証されたと扱わない。coverage は IR 自体を受け取らないため not_run。EntryReport.labels を将来 `validate_ir` の known_*_labels へ渡すために返すだけである。

結果は schema、catalog_root、manifest_sha256、phases、entries、assets、diagnostics、selection を持つ。選択が解決できれば各 payload の identity と正規化した lock_sha256 を返す。`has_errors` は error 診断の有無で、JSON の保存項目には含まれない。警告だけの通過も、制作許可、権利確認、人による採否を意味しない。

lock_sha256 の対象は明示選択した ResolvedItems の identity だけで、依存先の payload や内部素材の SHA を含まない。それらは当該検証時点で調べても、変更時に lock が変わる保証はない。参照先すべての snapshot や完全な再現条件の固定、依存全体の保存は P1 / P2 以降に残る。

## 診断

各診断には code、severity、phase、message と任意の entry / file / pointer / fix_hint がある。

| 対象 | 主な診断コード |
| --- | --- |
| 発見・構造 | MANIFEST_NOT_FOUND、MANIFEST_UNREADABLE、MANIFEST_JSON_INVALID、SCHEMA_UNSUPPORTED、FIELD_UNKNOWN、FIELD_MISSING、FIELD_TYPE、ANNOTATION_INVALID |
| 同一性 | ID_INVALID、VERSION_INVALID、ENTRY_DUPLICATE、KIND_UNKNOWN |
| ペイロード | PAYLOAD_NOT_FOUND、PAYLOAD_UNREADABLE、PAYLOAD_PATH_INVALID、PAYLOAD_SHA_MISMATCH、PAYLOAD_SHAPE_INVALID、PLACEHOLDER_UNRESOLVED |
| 参照 | REF_UNDEFINED、REF_VERSION_MISMATCH、REF_KIND_NOT_ALLOWED、REF_CYCLE、REF_AMBIGUOUS、REF_DEPENDENCY_BLOCKED |
| 制約・素材 | CONSTRAINT_INVALID、CONSTRAINT_VIOLATED、ASSET_NOT_FOUND、ASSET_UNREADABLE |
| 選択 | SELECTION_ENTRY_UNDEFINED、SELECTION_ENTRY_RETIRED、SELECTION_KIND_DUPLICATE、SELECTION_CATALOG_MISMATCH、SELECTION_ENTRY_BLOCKED、SELECTION_INVALID、ADHOC_PAYLOAD、SELECTION_UNREADABLE、SELECTION_JSON_INVALID |
| 能力 | CAPABILITY_UNKNOWN_ROUTE、CAPABILITY_UNSUPPORTED、CAPABILITY_LIMITED |

SELECTION_ENTRY_RETIRED、ADHOC_PAYLOAD、CAPABILITY_UNKNOWN_ROUTE、CAPABILITY_LIMITED は警告。追加した unreadable / ambiguous / blocked 診断は、元の提案で区別が必要だった状態を明示する。

## 後続工程（今回未着手）

| 工程 | 目的と開始条件 |
| --- | --- |
| P1 既存 registry の取り込み | 原本を変更せず manifest 草案を作る。登録対象と出所・権利メモは人が決める。P0 の結果を見た別依頼が必要。 |
| P2 出力保護 | 別名・排他作成、ApplyRecord、JSON snapshot。既存保存部の変更と canonical 出力の検証が必要。型宣言だけでは実装済みにならない。 |
| P3 差分と競合 | ApplyRecord と現物を比較。YMM4 保存後の項目特定子の安定性は未確認で、マージは別提案。 |
| P4 GUI | 選択・検証・差分・再開の導線。現行基準の遮断下で許す導線を別途判断する。 |
| P5 YMM4 接続 | openability の機械検査と、人が実機で開いて視聴する確認を分ける。 |

P0 の検証通過は production value や動画完成ではない。既存 registry、台本・素材・出力、共有 YMM4、GUI と runtime-state の制作 gate は今回の対象外である。

2026-11-01 の確認: `uv run pytest tests/test_catalog_contract.py` は 78 passed、0 skipped。実在 CLI ローダーとの 17 件の形の一致、診断、読み取り専用、型と schema の項目一致、開発用入口を確認した。新規 Python の `py_compile` も通過。P0 の到達は型と検証までで、P1 の取り込み以降は別依頼で着手する。
