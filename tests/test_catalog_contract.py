"""Read-only Catalog P0 contract, using disposable non-production fixtures."""
from __future__ import annotations

from dataclasses import asdict, fields
import hashlib
import importlib
import json
from pathlib import Path
import subprocess
import sys

import pytest

from src.contracts import catalog as contract
from src.pipeline.catalog_validate import validate_catalog


REPO = Path(__file__).resolve().parents[1]


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")


def manifest(entries=()):
    return {"schema": contract.CATALOG_MANIFEST_SCHEMA, "catalog_id": "test",
            "catalog_version": "1", "display_name": "test", "entries": list(entries)}


def entry(kind="motion_map", ident="a", version="1", **changes):
    value = {"kind": kind, "id": ident, "version": version, "status": "active",
             "display_name": "test", "payload": {"locator": ident + ".json",
             "base": "catalog_root", "format": "json"},
             "provenance": {"origin": "unrecorded", "origin_note": ""}}
    value.update(changes)
    return value


def ref(kind="motion_map", ident="a", version="1"):
    value = {"kind": kind, "id": ident}
    if version is not None:
        value["version"] = version
    return value


def selection(*items, **changes):
    value = {"schema": contract.CATALOG_SELECTION_SCHEMA, "catalog_id": "test",
             "catalog_version": "1", "items": list(items)}
    value.update(changes)
    return value


def chosen(kind="motion_map", ident="a", version="1"):
    return {"kind": kind, "ref": ref(kind, ident, version)}


def install(root, entries=(), payloads=None):
    root.mkdir(parents=True, exist_ok=True)
    write_json(root / "catalog.json", manifest(entries))
    for name, payload in (payloads or {}).items():
        write_json(root / name, payload)
    return root


def codes(result):
    return {item.code for item in result.diagnostics}


def assert_code(result, code, severity="error"):
    assert any(d.code == code and d.severity == severity for d in result.diagnostics), asdict(result)


def test_manifest_discovery_json_and_schema(tmp_path):
    assert_code(validate_catalog(tmp_path), "MANIFEST_NOT_FOUND")
    (tmp_path / "catalog.json").write_text("{", encoding="utf-8")
    assert_code(validate_catalog(tmp_path), "MANIFEST_JSON_INVALID")
    value = manifest()
    value["schema"] = "other"
    write_json(tmp_path / "catalog.json", value)
    assert_code(validate_catalog(tmp_path), "SCHEMA_UNSUPPORTED")


def test_manifest_unreadable_is_not_missing(tmp_path, monkeypatch):
    install(tmp_path)
    original = Path.open
    def guarded(path, *args, **kwargs):
        if path == tmp_path / "catalog.json":
            raise PermissionError("injected read denial")
        return original(path, *args, **kwargs)
    monkeypatch.setattr(Path, "open", guarded)
    result = validate_catalog(tmp_path)
    assert_code(result, "MANIFEST_UNREADABLE")
    assert "MANIFEST_NOT_FOUND" not in codes(result)


def test_invalid_root_locator_is_diagnostic():
    assert_code(validate_catalog(Path("\x00")), "MANIFEST_UNREADABLE")


@pytest.mark.parametrize("field,value,code", [
    ("entries", None, "FIELD_TYPE"), ("unexpected", True, "FIELD_UNKNOWN"),
    ("catalog_id", "Invalid ID", "ID_INVALID"),
    ("catalog_version", "../1", "VERSION_INVALID"),
    ("annotations", {"x": 1}, "ANNOTATION_INVALID"),
])
def test_manifest_diagnostics(tmp_path, field, value, code):
    data = manifest()
    data[field] = value
    write_json(tmp_path / "catalog.json", data)
    assert_code(validate_catalog(tmp_path), code)


def test_required_field_and_entry_identity(tmp_path):
    data = manifest()
    del data["catalog_id"]
    write_json(tmp_path / "catalog.json", data)
    assert_code(validate_catalog(tmp_path), "FIELD_MISSING")
    install(tmp_path, [entry(), entry(), entry(kind="unknown", ident="b")], {"a.json": {}})
    result = validate_catalog(tmp_path)
    assert_code(result, "ENTRY_DUPLICATE")
    assert_code(result, "KIND_UNKNOWN")


@pytest.mark.parametrize("mutation,code", [
    ({"id": "Upper"}, "ID_INVALID"), ({"version": "1/2"}, "VERSION_INVALID"),
    ({"status": 1}, "FIELD_TYPE"), ({"extra": "x"}, "FIELD_UNKNOWN"),
])
def test_entry_closed_fields(tmp_path, mutation, code):
    install(tmp_path, [entry(**mutation)], {"a.json": {}})
    assert_code(validate_catalog(tmp_path), code)


@pytest.mark.parametrize("field,value", [
    ("payload", []), ("provenance", None), ("requires", {"kind": "face_map"}),
    ("requires", [False]), ("constraints", [False]), ("annotations", []),
])
def test_malformed_nested_fields_return_diagnostics(tmp_path, field, value):
    install(tmp_path, [entry(**{field: value})], {"a.json": {}})
    result = validate_catalog(tmp_path)
    assert result.has_errors
    assert result.selection is None


@pytest.mark.parametrize("field,value", [("kind", []), ("kind", {}), ("id", []),
                                         ("id", {}), ("version", []), ("version", {})])
def test_malformed_reference_identity_is_diagnostic(tmp_path, field, value):
    requirement = ref("face_map", "b")
    requirement[field] = value
    install(tmp_path, [entry("face_map_bundle", requires=[requirement]), entry("face_map", "b")],
            {"a.json": {"bodies": {}}, "b.json": {}})
    result = validate_catalog(tmp_path, check_assets=False)
    assert result.has_errors
    assert next(e for e in result.entries if e.key.id == "a").usability == "blocked"


def test_payload_missing_sha_placeholder_and_escape(tmp_path):
    value = entry()
    install(tmp_path, [value])
    assert_code(validate_catalog(tmp_path), "PAYLOAD_NOT_FOUND")
    value["payload"]["sha256"] = "0" * 64
    install(tmp_path, [value], {"a.json": {"x": {}}})
    assert_code(validate_catalog(tmp_path), "PAYLOAD_SHA_MISMATCH")
    value["payload"].pop("sha256")
    install(tmp_path, [value], {"a.json": {"__X__": {}}})
    assert_code(validate_catalog(tmp_path), "PLACEHOLDER_UNRESOLVED")
    outside = tmp_path.parent / (tmp_path.name + "-outside.json")
    write_json(outside, {})
    value["payload"]["locator"] = "../" + outside.name
    install(tmp_path, [value])
    assert_code(validate_catalog(tmp_path), "PAYLOAD_PATH_INVALID")


def test_payload_unreadable_is_not_missing(tmp_path, monkeypatch):
    install(tmp_path, [entry()], {"a.json": {}})
    original = Path.open
    def guarded(path, *args, **kwargs):
        if path == tmp_path / "a.json":
            raise PermissionError("injected read denial")
        return original(path, *args, **kwargs)
    monkeypatch.setattr(Path, "open", guarded)
    result = validate_catalog(tmp_path)
    assert_code(result, "PAYLOAD_UNREADABLE")
    assert "PAYLOAD_NOT_FOUND" not in codes(result)


def test_payload_exact_hash_pin_and_independent_shape_errors(tmp_path):
    install(tmp_path, [entry()], {"a.json": {"x": {}}})
    value = entry()
    expected = hashlib.sha256((tmp_path / "a.json").read_bytes()).hexdigest()
    value["payload"]["sha256"] = expected
    write_json(tmp_path / "catalog.json", manifest([value]))
    result = validate_catalog(tmp_path)
    assert not result.has_errors
    assert result.entries[0].payload_sha256 == expected
    value["payload"].pop("sha256")
    write_json(tmp_path / "catalog.json", manifest([value]))
    (tmp_path / "a.json").write_text("{", encoding="utf-8")
    assert_code(validate_catalog(tmp_path), "PAYLOAD_SHAPE_INVALID")


@pytest.mark.parametrize("requires,expected", [
    ([ref("face_map", "missing")], "REF_UNDEFINED"),
    ([ref("face_map", "b", "2")], "REF_VERSION_MISMATCH"),
    ([ref("motion_map", "b")], "REF_KIND_NOT_ALLOWED"),
])
def test_reference_errors(tmp_path, requires, expected):
    source = entry("face_map_bundle", requires=requires)
    target_kind = requires[0]["kind"]
    install(tmp_path, [source, entry(target_kind, "b")], {"a.json": {"bodies": {}}, "b.json": {}})
    assert_code(validate_catalog(tmp_path, check_assets=False), expected)


def test_cycles_and_dependency_blocking_are_local(tmp_path):
    a = entry("face_map_bundle", requires=[ref("face_map", "b")])
    b = entry("face_map", "b", requires=[ref("face_map_bundle", "a")])
    c = entry("motion_map", "c")
    install(tmp_path, [a, b, c], {"a.json": {"bodies": {}}, "b.json": {}, "c.json": {}})
    result = validate_catalog(tmp_path, check_assets=False)
    assert_code(result, "REF_CYCLE")
    assert next(e for e in result.entries if e.key.id == "c").usability == "usable"
    b.pop("requires")
    (tmp_path / "b.json").unlink()
    write_json(tmp_path / "catalog.json", manifest([a, b, c]))
    result = validate_catalog(tmp_path, check_assets=False)
    assert_code(result, "REF_DEPENDENCY_BLOCKED")
    assert next(e for e in result.entries if e.key.id == "a").usability == "blocked"
    assert next(e for e in result.entries if e.key.id == "c").usability == "usable"
    blocked = validate_catalog(tmp_path, selection(chosen("face_map_bundle")), check_assets=False)
    assert_code(blocked, "SELECTION_ENTRY_BLOCKED")
    assert blocked.selection is None or not blocked.selection.items


def test_optional_version_reference_must_resolve_unambiguously(tmp_path):
    a = entry("face_map_bundle", requires=[ref("face_map", "b", None)])
    install(tmp_path, [a, entry("face_map", "b"), entry("face_map", "b", "2")],
            {"a.json": {"bodies": {}}, "b.json": {}})
    result = validate_catalog(tmp_path, check_assets=False)
    assert_code(result, "REF_AMBIGUOUS")
    assert next(e for e in result.entries if e.key.id == "a").usability == "blocked"
    result = validate_catalog(tmp_path, selection(chosen("face_map", "b", None)), check_assets=False)
    assert result.has_errors
    assert result.selection is None or not result.selection.items


@pytest.mark.parametrize("constraint,payload,expected", [
    ({"pointer": "/x/n", "rule": "number_range"}, {"x": {"n": 1}}, "CONSTRAINT_INVALID"),
    ({"pointer": "/x/n", "rule": "number_range", "minimum": 0}, {"x": {"n": -1}}, "CONSTRAINT_VIOLATED"),
    ({"pointer": "/x/n", "rule": "one_of", "allowed": ["a"]}, {"x": {"n": "b"}}, "CONSTRAINT_VIOLATED"),
    ({"pointer": "/x/n", "rule": "number_range", "minimum": True}, {"x": {"n": 1}}, "CONSTRAINT_INVALID"),
    ({"pointer": "/x/n", "rule": "number_range", "minimum": 2, "maximum": 1}, {"x": {"n": 1}}, "CONSTRAINT_INVALID"),
    ({"pointer": "/x/n", "rule": "number_range", "minimum": 0}, {"x": {"n": True}}, "CONSTRAINT_VIOLATED"),
    ({"pointer": "/x/*", "rule": "number_range", "minimum": 0}, {"x": {"n": 0, "m": 1}}, None),
    ({"pointer": "/a~1b/~0x", "rule": "number_range", "maximum": 1}, {"a/b": {"~x": 1}}, None),
])
def test_constraints(tmp_path, constraint, payload, expected):
    install(tmp_path, [entry(constraints=[constraint])], {"a.json": payload})
    result = validate_catalog(tmp_path, check_assets=False)
    if expected:
        assert_code(result, expected)
    else:
        assert not result.has_errors, asdict(result)


def test_large_finite_json_integers_are_valid_constraint_numbers(tmp_path):
    large = 10 ** 1000
    constraint = {"pointer": "/x/n", "rule": "number_range", "minimum": large, "maximum": large}
    install(tmp_path, [entry(constraints=[constraint])], {"a.json": {"x": {"n": large}}})
    result = validate_catalog(tmp_path, check_assets=False)
    assert not result.has_errors, asdict(result)


def test_assets_presence_unreadability_and_skipped(tmp_path, monkeypatch):
    install(tmp_path, [entry("bg_map")], {"a.json": {"x": "asset.bin"}})
    result = validate_catalog(tmp_path)
    assert_code(result, "ASSET_NOT_FOUND")
    assert result.assets[0].status == "not_found"
    (tmp_path / "asset.bin").write_bytes(b"x")
    original = Path.open
    def guarded(path, *args, **kwargs):
        if path == tmp_path / "asset.bin":
            raise PermissionError("injected read denial")
        return original(path, *args, **kwargs)
    monkeypatch.setattr(Path, "open", guarded)
    result = validate_catalog(tmp_path)
    assert_code(result, "ASSET_UNREADABLE")
    assert result.assets[0].status == "unreadable"
    assert "ASSET_NOT_FOUND" not in codes(result)
    result = validate_catalog(tmp_path, check_assets=False)
    assert result.phases["asset"] == "not_run"
    assert result.assets[0].status == "skipped"


@pytest.mark.parametrize("kind,payload,asset_name", [
    ("bg_map", {"x": "asset.bin"}, "asset.bin"),
    ("overlay_map", {"overlays": {"x": {"path": "asset.bin"}}}, "asset.bin"),
    ("se_map", {"se": {"x": "asset.bin"}}, "asset.bin"),
    ("face_map", {"x": {"y": {"part": "asset.bin"}}}, "asset.bin"),
    ("face_map_bundle", {"bodies": {"x": {"face_map": "face.json"}}}, "face.json"),
])
def test_kind_specific_asset_extraction(tmp_path, kind, payload, asset_name):
    install(tmp_path, [entry(kind)], {"a.json": payload})
    target = tmp_path / asset_name
    target.write_bytes(b"{}" if asset_name.endswith(".json") else b"x")
    result = validate_catalog(tmp_path)
    assert not result.has_errors, asdict(result)
    assert any(a.locator == asset_name and a.status == "present" for a in result.assets)


def test_selection_resolution_warnings_and_blocking(tmp_path):
    install(tmp_path, [entry(status="retired")], {"a.json": {}})
    result = validate_catalog(tmp_path, selection(chosen()), check_assets=False)
    assert_code(result, "SELECTION_ENTRY_RETIRED", "warning")
    assert not result.has_errors
    assert result.selection.items[0].key.id == "a"
    result = validate_catalog(tmp_path, selection(chosen(ident="absent")), check_assets=False)
    assert_code(result, "SELECTION_ENTRY_UNDEFINED")
    result = validate_catalog(tmp_path, selection(chosen(), chosen()), check_assets=False)
    assert_code(result, "SELECTION_KIND_DUPLICATE")
    result = validate_catalog(tmp_path, selection(chosen(), catalog_id="other"), check_assets=False)
    assert_code(result, "SELECTION_CATALOG_MISMATCH")
    (tmp_path / "a.json").unlink()
    result = validate_catalog(tmp_path, selection(chosen()), check_assets=False)
    assert_code(result, "SELECTION_ENTRY_BLOCKED")


def test_adhoc_is_warned_validated_and_never_silently_used(tmp_path):
    install(tmp_path)
    adhoc = tmp_path / "loose.json"
    write_json(adhoc, {"x": {}})
    choice = selection({"kind": "motion_map", "adhoc_locator": str(adhoc)})
    result = validate_catalog(tmp_path, choice, check_assets=False)
    assert_code(result, "ADHOC_PAYLOAD", "warning")
    assert not result.has_errors
    assert result.selection.items[0].adhoc
    write_json(adhoc, {"x": 1})
    result = validate_catalog(tmp_path, choice, check_assets=False)
    assert_code(result, "PAYLOAD_SHAPE_INVALID")
    assert result.selection is None or not result.selection.items


@pytest.mark.parametrize("items", [None, [False], [{"kind": "motion_map"}],
    [{"kind": "motion_map", "ref": False}],
    [{"kind": "motion_map", "ref": ref(), "adhoc_locator": "x"}],
])
def test_invalid_selection_structure_is_diagnostic(tmp_path, items):
    install(tmp_path)
    result = validate_catalog(tmp_path, selection(items=items))
    assert result.has_errors
    assert result.selection is None or not result.selection.items
    if isinstance(items, list) and items and isinstance(items[0], dict) and "ref" not in items[0]:
        assert_code(result, "SELECTION_INVALID")


def test_selection_lock_is_deterministic_and_payload_bound(tmp_path):
    install(tmp_path, [entry(), entry("group_motion_map", "b")], {"a.json": {}, "b.json": {}})
    a, b = chosen(), chosen("group_motion_map", "b")
    first = validate_catalog(tmp_path, selection(a, b), check_assets=False).selection
    second = validate_catalog(tmp_path, selection(b, a), check_assets=False).selection
    assert first.lock_sha256 == second.lock_sha256
    write_json(tmp_path / "a.json", {"x": {}})
    third = validate_catalog(tmp_path, selection(a, b), check_assets=False).selection
    assert third.lock_sha256 != first.lock_sha256


def test_capability_explicit_only_and_coverage_not_claimed(tmp_path):
    install(tmp_path, [entry()], {"a.json": {}})
    assert validate_catalog(tmp_path).phases["capability"] == "not_run"
    unknown = validate_catalog(tmp_path, capability_routes={})
    assert_code(unknown, "CAPABILITY_UNKNOWN_ROUTE", "warning")
    assert unknown.phases["capability"] == "not_run"
    unsupported = validate_catalog(tmp_path, capability_routes={"motion_map": "unsupported"})
    assert_code(unsupported, "CAPABILITY_UNSUPPORTED")
    assert unsupported.phases["capability"] == "failed"
    assert unsupported.phases["coverage"] == "not_run"
    for level in ("probe_only", "template_catalog_only"):
        limited = validate_catalog(tmp_path, capability_routes={"motion_map": level})
        assert_code(limited, "CAPABILITY_LIMITED", "warning")
        assert limited.phases["capability"] == "not_run"


def test_selected_dependency_capability_cannot_yield_usable_lock(tmp_path):
    source = entry("face_map_bundle", requires=[ref("face_map", "b")])
    install(tmp_path, [source, entry("face_map", "b")], {"a.json": {"bodies": {}}, "b.json": {}})
    result = validate_catalog(tmp_path, selection(chosen("face_map_bundle")), check_assets=False,
                              capability_routes={"face_map_bundle": "direct_proven", "face_map": "unsupported"})
    assert_code(result, "CAPABILITY_UNSUPPORTED")
    assert_code(result, "SELECTION_ENTRY_BLOCKED")
    assert result.selection is None or not result.selection.items


def snapshot(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file()}


def test_readonly_default_selection_not_applied_and_dataclass_selection(tmp_path):
    data = manifest([entry()])
    data["default_selection"] = [ref()]
    install(tmp_path, payloads={"a.json": {}})
    write_json(tmp_path / "catalog.json", data)
    before = snapshot(tmp_path)
    assert validate_catalog(tmp_path).selection is None
    typed = contract.Selection(schema=contract.CATALOG_SELECTION_SCHEMA, catalog_id="test",
        catalog_version="1", items=(contract.SelectionItem(kind="motion_map",
        ref=contract.EntryRef(kind="motion_map", id="a", version="1"), adhoc_locator=None),))
    assert not validate_catalog(tmp_path, typed).has_errors
    assert snapshot(tmp_path) == before


def test_schema_dataclass_fields_and_kinds_agree():
    schema = json.loads((REPO / "schemas/catalog_v1/catalog_manifest.schema.json").read_text(encoding="utf-8"))
    assert set(schema["properties"]) == {f.name for f in fields(contract.CatalogManifest)}
    for name, cls in [("entry", contract.CatalogEntry), ("payload", contract.PayloadRef),
                      ("provenance", contract.Provenance), ("entryRef", contract.EntryRef),
                      ("constraint", contract.ParamConstraint)]:
        assert set(schema["$defs"][name]["properties"]) == {f.name for f in fields(cls)}
    assert set(schema["$defs"]["kind"]["enum"]) == set(contract.ENTRY_KINDS) == set(contract.KIND_SPECS)
    assert schema["additionalProperties"] is False


PARITY_CASES = [
    ("slot_map", "_load_slot_contract", None, {"slots": {"x": None}}),
    ("slot_map", "_load_slot_contract", None, {"slots": {"x": 1}}),
    ("overlay_map", "_load_labeled_asset_map", "overlays", {"overlays": {"x": "a"}}),
    ("overlay_map", "_load_labeled_asset_map", "overlays", {"x": {}}),
    ("se_map", "_load_labeled_asset_map", "se", {"se": {"x": 1}}),
    ("motion_map", "_load_adapter_motion_map", None, {"x": {}}),
    ("motion_map", "_load_adapter_motion_map", None, {"x": []}),
    ("tachie_motion_map", "_load_tachie_motion_effects_map", None, {"motions": {"x": [{}]}}),
    ("tachie_motion_map", "_load_tachie_motion_effects_map", None, {"x": [1]}),
    ("tachie_motion_map", "_load_tachie_motion_effects_map", None, {"x": {"schema": "base_prop_oneshot", "delta_keyframes": {"X": {"Values": []}}}}),
    ("tachie_motion_map", "_load_tachie_motion_effects_map", None, {"x": {"schema": "base_prop_oneshot", "delta_keyframes": {}}}),
    ("group_motion_map", "_load_group_motion_map", None, {"x": {"mode": "relative"}}),
    ("group_motion_map", "_load_group_motion_map", None, {"group_motions": {"x": {"mode": "bad"}}}),
    ("face_map_bundle", "_load_face_map_bundle", None, {"bodies": {}}),
    ("face_map_bundle", "_load_face_map_bundle", None, {"bodies": {"x": {"face_map": 1}}}),
    ("skit_group_registry", "_load_skit_group_registry_contract", None, {}),
    ("skit_group_registry", "_load_skit_group_registry_contract", None, []),
]


@pytest.mark.parametrize("kind,loader_name,section,payload", PARITY_CASES)
def test_shape_parity_with_actual_cli_loader(tmp_path, kind, loader_name, section, payload):
    try:
        cli = importlib.import_module("src.cli.main")
    except Exception as exc:
        pytest.skip(f"actual CLI import failed: {type(exc).__name__}: {exc}")
    loader = getattr(cli, loader_name)
    install(tmp_path, [entry(kind)], {"a.json": payload})
    try:
        loader(tmp_path / "a.json", section) if section else loader(tmp_path / "a.json")
    except (ValueError, TypeError, AttributeError):
        cli_accepts = False
    else:
        cli_accepts = True
    result = validate_catalog(tmp_path, check_assets=False)
    assert ("PAYLOAD_SHAPE_INVALID" not in codes(result)) == cli_accepts, asdict(result)


def test_cli_json_stdout_and_exit_status(tmp_path):
    install(tmp_path, [entry()], {"a.json": {}})
    command = [sys.executable, str(REPO / "scripts/validate_catalog.py"), str(tmp_path), "--format", "json"]
    valid = subprocess.run(command, cwd=REPO, capture_output=True, text=True, timeout=30)
    assert valid.returncode == 0, valid.stderr
    assert json.loads(valid.stdout)["schema"] == contract.CATALOG_VALIDATION_SCHEMA
    (tmp_path / "catalog.json").write_text("{", encoding="utf-8")
    invalid = subprocess.run(command, cwd=REPO, capture_output=True, text=True, timeout=30)
    assert invalid.returncode == 1, invalid.stderr
    assert any(d["code"] == "MANIFEST_JSON_INVALID" for d in json.loads(invalid.stdout)["diagnostics"])
    install(tmp_path, [entry()], {"a.json": {}})
    path = tmp_path / "selection.json"
    write_json(path, selection(chosen(ident="missing")))
    invalid_selection = subprocess.run(command + ["--selection", str(path)], cwd=REPO,
                                       capture_output=True, text=True, timeout=30)
    assert invalid_selection.returncode == 1, invalid_selection.stderr
    assert any(d["code"] == "SELECTION_ENTRY_UNDEFINED" for d in json.loads(invalid_selection.stdout)["diagnostics"])
    for content, expected in [("{", "SELECTION_JSON_INVALID"), ("null", "FIELD_TYPE")]:
        path.write_text(content, encoding="utf-8")
        run = subprocess.run(command + ["--selection", str(path)], cwd=REPO,
                             capture_output=True, text=True, timeout=30)
        assert run.returncode == 1, run.stderr
        assert any(d["code"] == expected for d in json.loads(run.stdout)["diagnostics"])
    path.unlink()
    unreadable = subprocess.run(command + ["--selection", str(path)], cwd=REPO,
                                capture_output=True, text=True, timeout=30)
    assert unreadable.returncode == 1, unreadable.stderr
    assert any(d["code"] == "SELECTION_UNREADABLE" for d in json.loads(unreadable.stdout)["diagnostics"])
