"""内部データ契約（設計案）: 人間が管理する Registry / Template の Catalog。

人間が決めた値（ラベル、パス、パラメータ、出所の記述）を外部ファイルに置き、
システムは「読み込み・検証・参照解決・選択の固定」だけを行う。値そのものは持たない。
dataclass は検証済みデータの入れ物であり、データ不正は例外ではなく Diagnostic で返す。
P0 の型契約。編集保護の型は P2 以降の宣言のみで、保存処理は実装しない。
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Literal, Mapping

CATALOG_MANIFEST_SCHEMA = "nlmytgen.catalog_manifest.v1"
CATALOG_SELECTION_SCHEMA = "nlmytgen.catalog_selection.v1"
CATALOG_VALIDATION_SCHEMA = "nlmytgen.catalog_validation.v1"
CATALOG_APPLY_RECORD_SCHEMA = "nlmytgen.catalog_apply_record.v1"

ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9_-]{0,63}$")
VERSION_PATTERN = re.compile(r"^[0-9A-Za-z][0-9A-Za-z._-]{0,63}$")
SHA256_PATTERN = re.compile(r"^[0-9a-f]{64}$")
PLACEHOLDER_PATTERN = re.compile(r"__[A-Z0-9_]+__")  # registry_template の未置換記法

# ---- 列挙（閉じた集合。追加はコード側の変更 = KIND_SPECS の行追加を伴う） ----

EntryKind = Literal[
    "bg_map", "face_map", "face_map_bundle", "slot_map", "overlay_map", "se_map",
    "motion_map", "tachie_motion_map", "transition_map", "bg_anim_map",
    "group_motion_map", "skit_group_registry", "ymm4_template_source", "palette_ymmp",
]
ENTRY_KINDS = frozenset(EntryKind.__args__)  # type: ignore[attr-defined]

PayloadFormat = Literal["json", "ymmp"]
PathBase = Literal["catalog_root", "absolute"]
EntryStatus = Literal["active", "retired"]  # retired は再現用に解決できるが選択肢に出さない
Origin = Literal[
    "human_authored", "existing_file_adopted_as_is", "external_asset", "unrecorded"
]
ConstraintRule = Literal["number_range", "one_of"]
Severity = Literal["error", "warning", "info"]
Phase = Literal[
    "schema", "identity", "payload", "reference", "constraint",
    "asset", "selection", "capability", "coverage",
]
PhaseOutcome = Literal["passed", "failed", "not_run"]
AssetStatus = Literal["present", "not_found", "unreadable", "skipped"]
EntryUsability = Literal["usable", "blocked"]


@dataclass(frozen=True)
class KindSpec:
    """kind ごとの、コード側で固定する構造上の事実（ペイロード形式と適用先）。"""

    kind: str
    payload_format: PayloadFormat
    adapter_param: str | None  # patch_ymmp の引数名。None は adapter が直接受けない
    label_section: str | None  # ペイロード内でラベルを包むセクション名（無ければ最上位）
    may_require: frozenset[str] = frozenset()


KIND_SPECS: Mapping[str, KindSpec] = {
    s.kind: s
    for s in (
        KindSpec("bg_map", "json", "bg_map", None),
        KindSpec("face_map", "json", "face_map", None),
        KindSpec("face_map_bundle", "json", "face_map_bundle", "bodies", frozenset({"face_map"})),
        KindSpec("slot_map", "json", "slot_map", "slots"),
        KindSpec("overlay_map", "json", "overlay_map", "overlays"),
        KindSpec("se_map", "json", "se_map", "se"),
        KindSpec("motion_map", "json", "motion_map", None),
        KindSpec("tachie_motion_map", "json", "tachie_motion_effects_map", "motions"),
        KindSpec("transition_map", "json", "transition_map", None),
        KindSpec("bg_anim_map", "json", "bg_anim_map", None),
        KindSpec("group_motion_map", "json", "group_motion_map", "group_motions"),
        KindSpec(
            "skit_group_registry", "json", "skit_group_registry", None,
            frozenset({"ymm4_template_source"}),
        ),
        KindSpec("ymm4_template_source", "ymmp", "skit_group_template_source", None),
        KindSpec("palette_ymmp", "ymmp", None, None),
    )
}

# ---- Catalog マニフェスト（人間が編集するファイル: <catalog_root>/catalog.json） ----


@dataclass(frozen=True)
class PayloadRef:
    """既存の registry / ymmp ファイルへの参照。ペイロードの形式は既存ローダーのまま。"""

    locator: str  # base が catalog_root なら root からの相対。".." での root 外参照は不可
    base: PathBase
    format: PayloadFormat
    sha256: str | None  # 指定時は一致を必須にする（版の固定）。None は固定しない


@dataclass(frozen=True)
class Provenance:
    """出所の記録。システムは推測で埋めず、判断（権利など）もしない。"""

    origin: Origin
    origin_note: str  # origin が unrecorded のときのみ空文字を許す
    rights_note: str | None
    source_locator: str | None  # 取り込み元の旧ファイルの場所（移行時）


@dataclass(frozen=True)
class EntryRef:
    kind: str
    id: str
    version: str | None  # None = 版を問わない。範囲指定は持たない（一致比較のみ）


@dataclass(frozen=True)
class ParamConstraint:
    """人間が宣言するペイロード内の値の制約。値の既定は一切持たない。"""

    pointer: str  # ペイロード内の JSON Pointer。セグメント "*" は任意の1階層に一致
    rule: ConstraintRule
    minimum: float | None  # number_range のとき minimum / maximum の少なくとも一方
    maximum: float | None
    allowed: tuple[str | int | float, ...]  # one_of のとき非空


@dataclass(frozen=True)
class CatalogEntry:
    kind: str
    id: str
    version: str
    status: EntryStatus
    display_name: str
    payload: PayloadRef
    provenance: Provenance
    requires: tuple[EntryRef, ...] = ()
    constraints: tuple[ParamConstraint, ...] = ()
    annotations: Mapping[str, str] = field(default_factory=dict)  # 動作に使わない。メモ専用


@dataclass(frozen=True)
class CatalogManifest:
    schema: str  # == CATALOG_MANIFEST_SCHEMA
    catalog_id: str
    catalog_version: str
    display_name: str
    entries: tuple[CatalogEntry, ...]
    default_selection: tuple[EntryRef, ...] = ()  # GUI の初期選択。空なら何も事前選択しない
    annotations: Mapping[str, str] = field(default_factory=dict)


# ---- Selection（作品ごとに人間が選ぶ。<episode pack>/catalog_selection.json 予定） ----


@dataclass(frozen=True)
class SelectionItem:
    """ref か adhoc_locator のどちらか一方だけを持つ。adhoc は Catalog 外の既存ファイル。"""

    kind: str
    ref: EntryRef | None
    adhoc_locator: str | None


@dataclass(frozen=True)
class Selection:
    schema: str  # == CATALOG_SELECTION_SCHEMA
    catalog_id: str | None
    catalog_version: str | None
    items: tuple[SelectionItem, ...]  # 1 kind につき 1 件（adapter が kind ごとに 1 ファイルのため）


# ---- 検証結果（validate_catalog の戻り値） ----


@dataclass(frozen=True)
class EntryKey:
    kind: str
    id: str
    version: str


@dataclass(frozen=True)
class Diagnostic:
    code: str  # 例 "REF_UNDEFINED"。既存の ERROR コード書式（大文字_区切り）に合わせる
    severity: Severity
    phase: Phase
    message: str
    entry: EntryKey | None = None
    file: str | None = None  # 問題のあるファイル
    pointer: str | None = None  # ファイル内の JSON Pointer
    fix_hint: str | None = None  # GUI の修正導線: "edit_field" | "pick_file" | "choose_version" | "remove_entry"


@dataclass(frozen=True)
class AssetFinding:
    entry: EntryKey
    locator: str  # ペイロード内に書かれていた値
    resolved_path: str | None
    status: AssetStatus  # skipped = 確認できなかった。not_found（不存在）とは別
    sha256: str | None = None


@dataclass(frozen=True)
class EntryReport:
    key: EntryKey
    usability: EntryUsability
    labels: tuple[str, ...]  # ペイロードから抽出したラベル（validate_ir の known_*_labels の入力）
    payload_sha256: str | None


@dataclass(frozen=True)
class ResolvedItem:
    kind: str
    key: EntryKey | None  # adhoc のとき None
    payload_path: str
    payload_sha256: str
    adhoc: bool


@dataclass(frozen=True)
class ResolvedSelection:
    items: tuple[ResolvedItem, ...]
    lock_sha256: str  # items を正規化 JSON にした sha256。作品の再現条件に使う


@dataclass(frozen=True)
class CatalogValidationResult:
    schema: str  # == CATALOG_VALIDATION_SCHEMA
    catalog_root: str
    manifest_sha256: str | None
    phases: Mapping[str, PhaseOutcome]  # 構文・参照・素材・Adapter 能力を混同しないための段階別結果
    entries: tuple[EntryReport, ...]
    assets: tuple[AssetFinding, ...]
    diagnostics: tuple[Diagnostic, ...]
    selection: ResolvedSelection | None

    @property
    def has_errors(self) -> bool:
        return any(d.severity == "error" for d in self.diagnostics)


# ---- 編集保護（P2 以降で実装。ここでは契約のみ） ----

OutputState = Literal[
    "not_written", "unchanged_since_write", "modified_since_write", "missing", "record_missing"
]
InputState = Literal["same", "changed", "unavailable"]


@dataclass(frozen=True)
class FileIdentity:
    path: str
    sha256_bytes: str
    sha256_canonical_json: str | None  # JSON として読めるとき。整形差だけの変更を区別する


@dataclass(frozen=True)
class OwnedWrite:
    """自動処理が書いた項目。これ以外の差分は人間の編集として扱う（P3）。"""

    item_locator: str  # タイムライン項目の特定子。YMM4 保存後の安定性は未確認
    field_paths: tuple[str, ...]


@dataclass(frozen=True)
class ApplyRecord:
    """出力 .ymmp の隣に置く記録。出力を書いた時点の入力・Catalog・出力を固定する。"""

    schema: str  # == CATALOG_APPLY_RECORD_SCHEMA
    base_ymmp: FileIdentity
    ir: FileIdentity
    catalog_id: str | None
    catalog_version: str | None
    manifest_sha256: str | None
    selection_lock_sha256: str
    snapshot_dir: str  # 使った JSON ペイロードの複製先（pack 内の相対パス）
    adapter_options: Mapping[str, str | int | float | bool | None]
    output: FileIdentity
    owned_writes: tuple[OwnedWrite, ...]
    written_utc: str  # 記録用。計画の決定性（lock・変換結果）には含めない


@dataclass(frozen=True)
class ConflictReport:
    output_state: OutputState
    base_state: InputState
    ir_state: InputState
    catalog_state: InputState
    stop_scope: Literal["this_output_only"]  # 他の出力・他の作品は止めない
    next_output_path: str | None  # 既存出力を上書きせず、別名で新規作成する先
