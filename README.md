# NLMYTGen

NotebookLM の出力を YMM4 (ゆっくりMovieMaker4) 用 CSV に変換し、演出 IR (中間表現) で S-6 (背景・演出設定) の半自動化を目指すパイプライン。

**GUI**: リポジトリ直下の [`start-gui.bat`](start-gui.bat) は **Shift_JIS (CP932) で保存**すること（UTF-8 / UTF-8-BOM にすると cmd で壊れる場合があります）。起動の速さのため、**`.venv` が既にあるときは `uv sync --locked` をスキップ**します（強制したいときは `set NLMYTGEN_FORCE_UV_SYNC=1` のうえで実行）。GUI 依存が未導入なら起動スクリプトが `npm ci` で追跡済み lock を導入し、lock が固定するローカル Electron を起動します。

## ドキュメント最短経路（初日）

1. [AGENTS.md](AGENTS.md) — 短い入口ポインタ
2. [docs/REPO_LOCAL_RULES.md](docs/REPO_LOCAL_RULES.md) — 日常の実行・質問・検証・Git ルール
3. [CONTINUATION.md](CONTINUATION.md) — 150行以内の現在位置と次の decision point

GitHub 上で現在地だけを読む場合は
[docs/PROJECT_COCKPIT.md](docs/PROJECT_COCKPIT.md) を開いてください。機能全件は
[docs/FEATURE_REGISTRY.md](docs/FEATURE_REGISTRY.md)、複数 repo / worktree / sidequest の責務は
[docs/LANE_REGISTRY.md](docs/LANE_REGISTRY.md) にあります。詳細な文書地図は
[docs/NAV.md](docs/NAV.md) を参照してください（Claude Code 入口は
[.claude/CLAUDE.md](.claude/CLAUDE.md)）。

## 成果一覧（画像）

タスクの成果は、この一覧に載る画像・動画で示す。載らず進展が確かめられないタスクは完了にせず落とす。動画の追跡ファイルは現在ない。

| 成果 | 作ったタスク・版 | 画像 |
|---|---|---|
| 共通基盤ダッシュボード | common-foundation 2026-06-17 | [開く](docs/review/common-foundation-dashboard-2026-06-17.png) |
| Real Estate DX 視覚ストーリーボード | G-24 visual proof | [開く](samples/_probe/g24/real_estate_dx_visual_storyboard_proof.png) |
| Real Estate DX GUI 処理の詳細 | G-24 gui treatment | [開く](samples/_probe/g24/real_estate_dx_gui_treatment_detail_screenshot.png) |
| パイプライン smoke の GUI | pipeline_smoke | [開く](samples/_probe/pipeline_smoke/pipeline_smoke_gui_screenshot.png) |
| 野球ニュース インフォグラフィック | pipeline_smoke baseball | [開く](samples/_probe/pipeline_smoke/baseball_news_infographic/visual_treatment_proof.png) |
| 解説カード（導入） | newsroom visual_cards_v1 | [開く](samples/_probe/newsroom_handoff/visual_cards_v1/visual_card_cap_beat_fake_intro_001_01_v1.png) |
| サムネ（Amazon P0 phase1） | thumb_p0 | [開く](samples/thumb_p0_phase1_amazon.png) |
| サムネ最新記録 | v14 t4 2026-04-13 | [開く](samples/v14_t4_thumb_record_2026-04-13_a.png) |

## 目的

1. NotebookLM で生成した Audio Overview のトランスクリプトを、YMM4 の台本読込フォーマットに変換する (CSV 変換 -- 実装済み)
2. 台本から演出 IR を定義し、LLM (Custom GPT) が構造化された演出指示を出力できるようにする (IR 仕様・prompt・validator -- 基盤実装済み)
3. 演出 IR + Template Registry + YMM4 Adapter で、S-6（背景・演出設定）の face / bg / slot / overlay / SE / 一部 motion・transition・skit group を capability matrix の範囲で半自動化する (基盤実装済み、最終 creative judgement は手動)

音声・字幕投入は YMM4 台本読込が不動の主経路。Python の責務は「テキスト変換 + 演出 IR 定義」であり、台本の品質は NotebookLM が生成する。

## 非目的

以下はこのプロジェクトの現行実装には含まれない:

- Python / Voicevox / MoviePy による直接動画生成
- NotebookLM を迂回した LLM による主台本生成
- ブラウザ向け **Web UI** / **API サーバー**（デスクトップの Electron GUI はスコープ内。[`gui/`](gui/)）
- YouTube 連携 / アップロード自動化 (台帳上は hold)
- RSS / OPML / Inoreader / topic clustering / NotebookLM source-pack selection (`newsroom-yt-pipeline` 側の上流編集責務)
- 自前の音声合成 / TTS
- サムネイル生成
- .ymmp のゼロからの生成 (音声ファイル参照を含むため外部生成不可能。台本読込後の限定的な後段適用は patch-ymmp で実施)
- 素材の自動取得・ダウンロード (素材選定・収集は人間の責務)
- 多バックエンド対応 / プラグイン機構

## パイプライン

```
NotebookLM          Python (this repo)         LLM (Custom GPT)        YMM4
───────────         ──────────────────         ────────────────        ────
ソース投入 →
Audio Overview →
テキスト化 →        入力ファイル受取 →
                    パース・正規化 →
                    構造化スクリプト →
                    話者マッピング →
                    CSV 生成 →                                         台本読込 →
                    バリデーション →                                    音声合成 →
                                                                       字幕配置 →
                    台本テキスト ───→ Writer IR 生成 ──→                       ↓
                                      (scene_preset +                  [ymmp]
                                       optional override)                ↓
                                                  ↓                      ↓
                    Template Registry ── 意味ラベル→リソース解決           ↓
                                                  ↓                      ↓
                    YMM4 Adapter (patch-ymmp) ── face/bg 差し替え ──→ [ymmp']
                                                                       ↓
                                                            ──→ S-6 演出微調整 →
                                                                       レンダリング
```

**Path A (実装済み):** CSV 変換 → YMM4 台本読込 → 音声 + 字幕
**Path B (三層責務):** 台本 → Writer IR (LLM) → Template Registry (解決) → YMM4 Adapter (patch-ymmp) → S-6 微調整

## 入力

NotebookLM 由来のテキストファイル。以下のフォーマットを受け付ける:

- **CSV** (.csv): 2列 (話者名, テキスト)。ヘッダー行は自動スキップ
- **テキスト** (.txt): 話者タグ付き対話 (`Speaker: text` 形式)
- **ラベルなしテキスト** (.txt + `--unlabeled`): 話者タグなしの生テキスト。行交互で 2 話者 (Speaker_A/Speaker_B) に自動割当
- BOM 付き UTF-8 も自動対応

## 出力

YMM4 台本読込用 CSV:
- 2列、ヘッダーなし、UTF-8、カンマ区切り
- 列1: YMM4 キャラクター名
- 列2: 発話テキスト

## 使い方

### H-01 Packaging Brief の空テンプレ（品質診断の前段）

```bash
# Markdown テンプレ（仕様 v0.1 §5 相当）をファイルへ
python -m src.cli.main emit-packaging-brief-template -o packaging_brief.md

# 最小 JSON 骨格（score-evidence 等でそのまま読める形）
python -m src.cli.main emit-packaging-brief-template --format json -o packaging_brief.json
```

### CLI 一覧（抜粋）

```bash
# Episode 002 local reviewer packet (no YMM4 launch/import/render)
python -m src.cli.main build-surface-reviewer-packet --package production_pilots/yukkuri_newsroom_content_spine_002 --artifact-id episode_002_surface_alignment_repair_and_reviewer_packet_v1

# Episode 002 focused dark review brief (prior source record)
python -m src.cli.main build-focused-review-brief --package production_pilots/yukkuri_newsroom_content_spine_002 --artifact-id episode_002_focused_review_brief_dark_surface_v1

# Episode 002 compact review cockpit (weak-pass evaluated prototype)
python -m src.cli.main build-review-cockpit-compact --package production_pilots/yukkuri_newsroom_content_spine_002 --artifact-id episode_002_review_cockpit_compact_v1

# Episode 002 review layout research (pattern benchmark and wireframes)
python -m src.cli.main build-review-layout-research --package production_pilots/yukkuri_newsroom_content_spine_002 --artifact-id episode_002_review_layout_research_and_pattern_benchmark_v1

# CSV 生成
python -m src.cli.main build-csv input.txt -o output.csv --speaker-map Host1=れいむ,Host2=まりさ

# 話者マッピングファイルを使用 (JSON or key=value テキスト)
python -m src.cli.main build-csv input.txt --speaker-map-file speakers.json

# プレビュー (CSV を書かずに結果を確認)
python -m src.cli.main build-csv input.txt --speaker-map Host1=れいむ --dry-run

# 統計表示付き
python -m src.cli.main build-csv input.txt --speaker-map Host1=れいむ --stats

# 入力検証
python -m src.cli.main validate input.txt

# 入力の詳細分析 + マッピングプレビュー
python -m src.cli.main inspect input.txt --speaker-map Host1=れいむ,Host2=まりさ

# 話者マッピングテンプレートを自動生成
python -m src.cli.main generate-map input.txt > speakers.txt
# speakers.txt を編集して --speaker-map-file で使用

# B-15 Phase 1: 外部 LLM / Automation に渡す cue packet を生成
python -m src.cli.main build-cue-packet input.txt -o cue_packet.md

# JSON packet として出力
python -m src.cli.main build-cue-packet input.txt --format json -o cue_packet.json

# packet markdown/json と workflow proof 雛形をまとめて出力
python -m src.cli.main build-cue-packet input.txt --bundle-dir samples

# B-16: 外部 LLM / Automation に渡す diagram brief packet を生成
python -m src.cli.main build-diagram-packet input.txt -o diagram_packet.md

# diagram packet markdown/json と workflow proof 雛形をまとめて出力
python -m src.cli.main build-diagram-packet input.txt --bundle-dir samples

# 同一話者の連続発話を結合
python -m src.cli.main build-csv input.txt --merge-consecutive --speaker-map Host1=れいむ

# 表示幅ベースで字幕はみ出しを抑える
python -m src.cli.main build-csv input.txt --speaker-map Host1=れいむ,Host2=まりさ --max-lines 2 --chars-per-line 40 --stats

# 2行字幕向けに自然な改行を入れつつ、長い一文は節単位で積極的に分ける
python -m src.cli.main build-csv input.txt --speaker-map Host1=れいむ,Host2=まりさ --max-lines 2 --chars-per-line 40 --balance-lines --stats

# ラベルなし NLM transcript (話者タグなしの生テキスト)
python -m src.cli.main build-csv transcript.txt --unlabeled --speaker-map Speaker_A=れいむ,Speaker_B=まりさ

# ラベルなし + 連続結合 + 統計
python -m src.cli.main build-csv transcript.txt --unlabeled --merge-consecutive --speaker-map Speaker_A=れいむ,Speaker_B=まりさ --stats

# 複数ファイル一括処理 (各ファイルに {stem}_ymm4.csv を生成)
python -m src.cli.main build-csv file1.txt file2.txt file3.txt --speaker-map Host1=れいむ,Host2=まりさ
```

## ランタイム診断と private artifact 検証

別端末では、依存関係を tracked lock から復元した後に次の read-only doctor を使う。

```powershell
uv run python -m src.cli.main doctor-runtime --profile all --deep --format json
```

profile は `code`（Python / Node / Electron / Git）、`review`（受理済みMP4）、
`render`（YMM4 / media tool / source project / 9素材）、`regenerate`
（render基盤 / manifest / provenance / 既存episode pipeline）を独立に判定する。
`--require-profile code` のように指定した場合だけ、そのprofileがreadyでなければ
終了コード1になる。通常の `all` はprivate data不在をcode regressionにしない。

受領候補を検査するときは `--artifact-root <staging-root>` を追加する。versioned
contractに対して相対path、SHA-256、既存destination衝突を検証し、提案先だけを返す。
doctorはprivate bytesのcopy、上書き、削除、展開、YMM4起動、render、再生を行わない。
profileがreadyでない場合は、JSONの`blocking_checks`と`consumer_effect`を読む。
`code`はtracked lockから依存を復元してGitをcleanにし、private profileはnamed
recipientと別途のtransfer authorityを確定してから不足artifactを用意する。

詳細な結果と境界は
[`RUNTIME_DOCTOR_PRIVATE_INGEST_2026-07-25.md`](docs/verification/RUNTIME_DOCTOR_PRIVATE_INGEST_2026-07-25.md)
を参照する。

## 開発環境とテスト

このリポジトリは `uv` を推奨する。`pytest` は `pyproject.toml` の
optional `dev` にあるため、開発 checkout では extra を明示する。`uv.lock` と
`gui/package-lock.json` は依存集合の追跡正本であり、通常の導入では更新しない。

```bash
uv sync --extra dev --locked
npm --prefix gui ci
npm --prefix gui ls --depth=0
node -p "require('./gui/node_modules/electron/package.json').version"
uv run python scripts/check_project_state_sync.py
```

manifest を意図的に変更する slice だけが対応する lock を更新し、manifest と lock を
同じ commit で review する。通常の drift check は `uv lock --check` と
`cd gui && npm ci --dry-run --ignore-scripts --no-audit --no-fund` を使う。
GUI の現行 lock は Electron 43.2.0 を解決する（35.7.5 からの major 更新と互換確認は
commit `21194b6`、テストは `tests/test_electron_43_compatibility_contract.py`）。

状態面を変更したときは上記 checker を明示的に実行すると、runtime と cockpit の
共有フィールド、更新日、README からの導線を検査できる。自動 Stop hook ではない。

現在の green baseline は、変更対象の narrow test を選ぶ方式です。今回の
state alignment と Episode 002 観測経路は次で検証できます。

```powershell
uv run pytest tests/test_guardrails.py tests/test_project_state_sync.py tests/test_ymm4_observation_readback_pack.py tests/test_ymm4_import_ready_pack.py tests/test_local_edit_slice_execution_pack.py tests/test_real_input_replacement_readiness_pack.py -q
```

`uv run pytest` の全体 baseline には、生成済み artifact / 旧絶対 path の既知 drift
（2026-07-10 の監査実行で 22 failures）があり、一部の生成テストは
追跡済み fixture を書き換える。通常開発の既定 gate にはせず、明示した Integrity /
Triage slice で clean-state snapshot を取ってから隔離・修復する。

pytest は `src/` または `tests/` を変更したブロックの終わりに、変更対象の narrow
test から走らせる。integration テストは `conftest.py` で default-skip、全件走らせたい
時だけ `NLMYTGEN_PYTEST_FULL=1 uv run pytest`。上記の既知 full-suite drift と tracked
fixture write を解消するまでは、通常 closeout で全体実行しない。

WSL で実行する場合は `TMPDIR=/tmp TMP=/tmp TEMP=/tmp` を設定してから `pytest` を実行すると一時ファイルのパスずれを避けられる。

## LLM の役割

このプロジェクトで LLM を使う場合、責務は以下に限定する:

- transcript / notes の構造化
- セグメント化
- タイトル・見出し・要約の補助
- CSV 向けフィールド整形

LLM は NotebookLM の代替としての主台本生成には使わない。
LLM の主要な新しい役割は、台本から演出 IR (構造化 JSON) を生成すること (G-05 v4 プロンプト)。IR は意味ラベルのみを含み、座標・ファイルパスはテンプレート定義側で解決する。
Phase 1 では `build-cue-packet` により、外部 LLM / Automation に渡す text-only cue packet を生成する。
現在の cue contract は、section ごとに `主背景 1 つ + 補助素材 1 つ` を基本とし、音の cue は optional 扱いに寄せている。
図作成 bottleneck 向けには `build-diagram-packet` により、図版そのものではなく「図作成前の text-only brief」を生成できる。
