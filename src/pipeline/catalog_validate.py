"""Read-only Catalog validation; no adapter, GUI, or production actions.

Payload checks deliberately mirror the small CLI loaders, rather than importing
the CLI or claiming that a structurally valid file is production-ready.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from collections.abc import Mapping
from dataclasses import asdict, is_dataclass
from pathlib import Path, PureWindowsPath
from typing import Any

from src.contracts.catalog import (
    CATALOG_MANIFEST_SCHEMA, CATALOG_SELECTION_SCHEMA, CATALOG_VALIDATION_SCHEMA,
    ENTRY_KINDS, ID_PATTERN, VERSION_PATTERN, SHA256_PATTERN, PLACEHOLDER_PATTERN,
    KIND_SPECS, AssetFinding, CatalogValidationResult, Diagnostic, EntryKey,
    EntryReport, ResolvedItem, ResolvedSelection, Selection,
)
from src.pipeline.factory_contract_v2 import sha256_json


_PHASES = ("schema", "identity", "payload", "reference", "constraint", "asset",
           "selection", "capability", "coverage")


def _pointer(value: object) -> str:
    return str(value).replace("~", "~0").replace("/", "~1")


def _number(value: object) -> bool:
    return type(value) is int or type(value) is float and math.isfinite(value)


class _Validator:
    def __init__(self, root: Path, check_assets: bool):
        self.root = root
        self.check_assets = check_assets
        self.manifest_path = root / "catalog.json"
        self.diagnostics: list[Diagnostic] = []
        self.assets: list[AssetFinding] = []
        self.phases = dict.fromkeys(_PHASES, "not_run")
        self.blocked: set[EntryKey] = set()
        self.key: EntryKey | None = None
        self.file = str(self.manifest_path)

    def diag(self, code: str, phase: str, message: str, pointer: str | None = None,
             *, severity: str = "error", key: EntryKey | None = None,
             file: str | None = None, hint: str | None = "edit_field") -> None:
        entry = key if key is not None else self.key
        self.diagnostics.append(Diagnostic(code, severity, phase, message, entry,
                                           file or self.file, pointer, hint))
        if severity == "error":
            self.phases[phase] = "failed"
            if entry is not None:
                self.blocked.add(entry)

    def fields(self, raw: object, allowed: set[str], required: set[str], pointer: str,
               phase: str = "schema") -> bool:
        if not isinstance(raw, Mapping):
            self.diag("FIELD_TYPE", phase, "Expected an object", pointer)
            return False
        for name in sorted(raw, key=str):
            if name not in allowed:
                self.diag("FIELD_UNKNOWN", phase, f"Unknown field: {name}", pointer + "/" + _pointer(name))
        for name in sorted(required - raw.keys()):
            self.diag("FIELD_MISSING", phase, f"Required field: {name}", pointer + "/" + name)
        return True

    def string(self, raw: Mapping, name: str, pointer: str, *, nonempty: bool = False,
               nullable: bool = False, phase: str = "schema") -> bool:
        if name not in raw:
            return False
        value = raw[name]
        if nullable and value is None:
            return True
        if not isinstance(value, str) or (nonempty and not value):
            self.diag("FIELD_TYPE", phase, f"{name} must be {'a nonempty' if nonempty else 'a'} string", pointer + "/" + name)
            return False
        return True

    def choice(self, raw: Mapping, name: str, values: set | frozenset, pointer: str,
               phase: str = "schema", code: str = "FIELD_TYPE") -> None:
        if name in raw and (not isinstance(raw[name], str) or raw[name] not in values):
            self.diag(code, phase, f"{name} must be one of {sorted(values)}", pointer + "/" + name)

    def annotations(self, raw: Mapping, pointer: str) -> None:
        if "annotations" not in raw:
            return
        value = raw["annotations"]
        if (not isinstance(value, Mapping) or len(value) > 32 or
                any(not isinstance(k, str) or not isinstance(v, str) or len(v) > 2000
                    for k, v in value.items())):
            self.diag("ANNOTATION_INVALID", "schema", "Annotations must contain at most 32 string notes, each at most 2000 characters", pointer + "/annotations")

    def identity(self, raw: Mapping, pointer: str, *, version_optional: bool = False,
                 phase: str = "identity") -> None:
        self.choice(raw, "kind", ENTRY_KINDS, pointer, phase, "KIND_UNKNOWN")
        for name, pattern, code in (("id", ID_PATTERN, "ID_INVALID"),
                                    ("version", VERSION_PATTERN, "VERSION_INVALID")):
            if name == "version" and version_optional and raw.get(name) is None:
                continue
            if name in raw and (not isinstance(raw[name], str) or not pattern.fullmatch(raw[name])):
                self.diag(code, phase, f"Invalid {name}", pointer + "/" + name)

    def ref_schema(self, raw: object, pointer: str, *, phase: str = "schema",
                   nullable_version: bool = False) -> bool:
        if not self.fields(raw, {"kind", "id", "version"}, {"kind", "id"}, pointer, phase):
            return False
        self.identity(raw, pointer, version_optional=True, phase=phase)
        if "version" in raw and raw["version"] is None and not nullable_version:
            self.diag("FIELD_TYPE", phase, "version must be a string when supplied", pointer + "/version")
        return True

    def array(self, raw: Mapping, name: str, pointer: str, *, phase: str = "schema") -> list | tuple:
        value = raw.get(name, [])
        if not isinstance(value, (list, tuple)):
            self.diag("FIELD_TYPE", phase, f"{name} must be an array", pointer + "/" + name)
            return []
        return value

    def entry_schema(self, raw: object, pointer: str) -> bool:
        start = len(self.diagnostics)
        required = {"kind", "id", "version", "status", "display_name", "payload", "provenance"}
        if not self.fields(raw, required | {"requires", "constraints", "annotations"}, required, pointer):
            return False
        self.identity(raw, pointer)
        self.choice(raw, "status", {"active", "retired"}, pointer)
        self.string(raw, "display_name", pointer, nonempty=True)
        self.annotations(raw, pointer)
        payload = raw.get("payload")
        if "payload" in raw and self.fields(payload, {"locator", "base", "format", "sha256"},
                                             {"locator", "base", "format"}, pointer + "/payload"):
            self.string(payload, "locator", pointer + "/payload", nonempty=True)
            self.choice(payload, "base", {"catalog_root", "absolute"}, pointer + "/payload")
            self.choice(payload, "format", {"json", "ymmp"}, pointer + "/payload")
            if "sha256" in payload and (not isinstance(payload["sha256"], str) or not SHA256_PATTERN.fullmatch(payload["sha256"])):
                self.diag("FIELD_TYPE", "schema", "sha256 must be 64 lowercase hexadecimal characters", pointer + "/payload/sha256")
        provenance = raw.get("provenance")
        if "provenance" in raw and self.fields(provenance, {"origin", "origin_note", "rights_note", "source_locator"},
                                                  {"origin", "origin_note"}, pointer + "/provenance"):
            self.choice(provenance, "origin", {"human_authored", "existing_file_adopted_as_is", "external_asset", "unrecorded"}, pointer + "/provenance")
            self.string(provenance, "origin_note", pointer + "/provenance", nonempty=provenance.get("origin") != "unrecorded")
            for name in ("rights_note", "source_locator"):
                self.string(provenance, name, pointer + "/provenance")
        for i, ref in enumerate(self.array(raw, "requires", pointer)):
            self.ref_schema(ref, f"{pointer}/requires/{i}")
        for i, constraint in enumerate(self.array(raw, "constraints", pointer)):
            self.constraint_schema(constraint, f"{pointer}/constraints/{i}")
        return not any(d.severity == "error" for d in self.diagnostics[start:])

    def constraint_schema(self, raw: object, pointer: str) -> None:
        if not self.fields(raw, {"pointer", "rule", "minimum", "maximum", "allowed"}, {"pointer", "rule"}, pointer):
            return
        valid = True
        path = raw.get("pointer")
        if not isinstance(path, str) or not path.startswith("/") or re.search(r"~(?![01])", path):
            valid = False
        rule = raw.get("rule")
        if rule not in ("number_range", "one_of"):
            valid = False
        for name in ("minimum", "maximum"):
            if name in raw and not _number(raw[name]):
                valid = False
        if rule == "number_range":
            if not any(name in raw for name in ("minimum", "maximum")):
                valid = False
            if _number(raw.get("minimum")) and _number(raw.get("maximum")) and raw["minimum"] > raw["maximum"]:
                valid = False
        if "allowed" in raw:
            values = raw["allowed"]
            if not isinstance(values, (list, tuple)) or not values or any(not isinstance(v, str) and not _number(v) for v in values):
                valid = False
        elif rule == "one_of":
            valid = False
        if not valid:
            self.diag("CONSTRAINT_INVALID", "constraint", "Invalid JSON pointer or rule parameters", pointer)

    def payload_path(self, payload: Mapping, pointer: str) -> Path | None:
        locator = payload["locator"]
        try:
            path = Path(locator)
            absolute = path.is_absolute() or PureWindowsPath(locator).is_absolute()
            if payload["base"] == "absolute":
                if not absolute or not path.is_absolute():
                    raise ValueError("An absolute locator is required")
                return path.resolve()
            if absolute or PureWindowsPath(locator).drive:
                raise ValueError("A catalog-relative locator is required")
            resolved = (self.root / path).resolve()
            if not resolved.is_relative_to(self.root):
                raise ValueError("Catalog-relative payload escapes catalog root")
            return resolved
        except (OSError, ValueError, RuntimeError) as exc:
            self.diag("PAYLOAD_PATH_INVALID", "payload", str(exc), pointer)
            return None

    def read_payload(self, path: Path, kind: str, expected_sha: str | None,
                     pointer: str) -> tuple[Any, str | None, tuple[str, ...]]:
        try:
            data = path.read_bytes()
        except FileNotFoundError:
            self.diag("PAYLOAD_NOT_FOUND", "payload", "Payload file was not found", pointer, file=str(path), hint="pick_file")
            return None, None, ()
        except (OSError, ValueError) as exc:
            self.diag("PAYLOAD_UNREADABLE", "payload", f"Payload could not be read: {exc}", pointer, file=str(path), hint="pick_file")
            return None, None, ()
        digest = hashlib.sha256(data).hexdigest()
        if expected_sha is not None and digest != expected_sha:
            self.diag("PAYLOAD_SHA_MISMATCH", "payload", "Payload bytes differ from declared sha256", pointer, file=str(path))
        try:
            # Parse precisely the bytes whose identity is reported; reject JSON's
            # nonstandard NaN/Infinity, which cannot participate in a JSON lock.
            raw = json.loads(data.decode("utf-8-sig"), parse_constant=lambda value: (_ for _ in ()).throw(ValueError(value)))
        except (UnicodeError, ValueError, RecursionError) as exc:
            self.diag("PAYLOAD_SHAPE_INVALID", "payload", f"Payload is not valid JSON: {exc}", pointer, file=str(path))
            return None, digest, ()
        if not _shape(kind, raw):
            self.diag("PAYLOAD_SHAPE_INVALID", "payload", f"Payload does not match the {kind} loader shape", pointer, file=str(path))
        for location in _placeholders(raw):
            self.diag("PLACEHOLDER_UNRESOLVED", "payload", "Template placeholder is unresolved", location, file=str(path))
        return raw, digest, _labels(kind, raw)

    def assets_for(self, key: EntryKey, kind: str, raw: Any, path: Path) -> set[str]:
        labels: set[str] = set()
        if not isinstance(raw, dict):
            return labels
        for locator, pointer, nested in _asset_refs(kind, raw):
            resolved: Path | None = None
            try:
                resolved = (path.parent / locator).resolve()
            except (OSError, ValueError, RuntimeError) as exc:
                self.assets.append(AssetFinding(key, locator, None, "unreadable" if self.check_assets else "skipped"))
                if self.check_assets:
                    self.diag("ASSET_UNREADABLE", "asset", f"Invalid asset locator: {exc}", pointer, file=str(path))
                continue
            if not self.check_assets:
                self.assets.append(AssetFinding(key, locator, str(resolved), "skipped"))
                continue
            try:
                data = resolved.read_bytes()
            except FileNotFoundError:
                self.assets.append(AssetFinding(key, locator, str(resolved), "not_found"))
                self.diag("ASSET_NOT_FOUND", "asset", "Asset file was not found", pointer, file=str(resolved), hint="pick_file")
                continue
            except (OSError, ValueError) as exc:
                self.assets.append(AssetFinding(key, locator, str(resolved), "unreadable"))
                self.diag("ASSET_UNREADABLE", "asset", f"Asset could not be read: {exc}", pointer, file=str(resolved), hint="pick_file")
                continue
            self.assets.append(AssetFinding(key, locator, str(resolved), "present", hashlib.sha256(data).hexdigest()))
            if nested:
                try:
                    face = json.loads(data.decode("utf-8-sig"))
                except (ValueError, UnicodeError, RecursionError):
                    face = None
                if not _shape("face_map", face):
                    self.diag("PAYLOAD_SHAPE_INVALID", "asset", "Bundle face_map is not a valid face map", pointer, file=str(resolved))
                    continue
                for location in _placeholders(face):
                    self.diag("PLACEHOLDER_UNRESOLVED", "asset", "Bundle face_map placeholder is unresolved", location, file=str(resolved))
                labels.update(_labels("face_map", face))
                self.assets_for(key, "face_map", face, resolved)
        return labels


def _section(kind: str, raw: dict) -> dict:
    name = KIND_SPECS[kind].label_section
    return raw[name] if name and isinstance(raw.get(name), dict) else raw


def _shape(kind: str, raw: Any) -> bool:
    if not isinstance(raw, dict):
        return False
    section = _section(kind, raw)
    if kind == "bg_map":
        return all(isinstance(value, str) for value in raw.values())
    if kind == "face_map":
        return all(isinstance(faces, dict) and all(isinstance(parts, dict) and all(isinstance(value, str) for value in parts.values()) for parts in faces.values()) for faces in raw.values())
    if kind == "face_map_bundle":
        return isinstance(raw.get("bodies"), dict) and all(isinstance(spec, dict) and isinstance(spec.get("face_map"), str) for spec in raw["bodies"].values())
    if kind == "slot_map":
        return all(value is None or isinstance(value, dict) for value in section.values())
    if kind in ("overlay_map", "se_map"):
        return all(isinstance(value, (str, dict)) for value in section.values())
    if kind == "tachie_motion_map":
        for value in section.values():
            if isinstance(value, dict) and value.get("schema") == "base_prop_oneshot":
                deltas = value.get("delta_keyframes")
                if not isinstance(deltas, dict) or not deltas or not all(isinstance(prop, dict) and isinstance(prop.get("Values"), list) for prop in deltas.values()):
                    return False
            elif not isinstance(value, list) or not all(isinstance(item, dict) for item in value):
                return False
        return True
    if kind == "group_motion_map":
        return all(isinstance(spec, dict) and spec.get("mode", "absolute") in ("absolute", "relative") for spec in section.values())
    if kind in ("motion_map", "transition_map", "bg_anim_map"):
        return all(isinstance(value, dict) for value in raw.values())
    # Existing skit loader checks an object only. YMMP checking is deliberately
    # limited to a JSON object here; YMM4 openability belongs to a later slice.
    return True


def _labels(kind: str, raw: Any) -> tuple[str, ...]:
    if not isinstance(raw, dict) or kind in ("ymm4_template_source", "palette_ymmp", "face_map_bundle"):
        return ()
    if kind == "face_map":
        return tuple(sorted({label for faces in raw.values() if isinstance(faces, dict) for label in faces}))
    if kind == "skit_group_registry":
        return tuple(sorted(raw.get("templates", {}))) if isinstance(raw.get("templates"), dict) else ()
    return tuple(sorted(_section(kind, raw)))


def _placeholders(raw: Any, pointer: str = ""):
    if isinstance(raw, str) and PLACEHOLDER_PATTERN.search(raw):
        yield pointer
    elif isinstance(raw, dict):
        for key, value in raw.items():
            child = pointer + "/" + _pointer(key)
            if PLACEHOLDER_PATTERN.search(key):
                yield child
            yield from _placeholders(value, child)
    elif isinstance(raw, list):
        for i, value in enumerate(raw):
            yield from _placeholders(value, pointer + "/" + str(i))


def _asset_refs(kind: str, raw: dict):
    section = _section(kind, raw)
    prefix = "/" + KIND_SPECS[kind].label_section if section is not raw else ""
    if kind == "bg_map":
        for label, value in raw.items():
            if isinstance(value, str):
                yield value, "/" + _pointer(label), False
    elif kind in ("overlay_map", "se_map"):
        for label, value in section.items():
            if isinstance(value, str):
                yield value, prefix + "/" + _pointer(label), False
            elif isinstance(value, dict) and isinstance(value.get("path"), str):
                yield value["path"], prefix + "/" + _pointer(label) + "/path", False
    elif kind == "face_map":
        for char, faces in raw.items():
            if not isinstance(faces, dict):
                continue
            for label, parts in faces.items():
                if isinstance(parts, dict):
                    for part, value in parts.items():
                        if isinstance(value, str):
                            yield value, "/" + "/".join(map(_pointer, (char, label, part))), False
    elif kind == "face_map_bundle":
        for body, spec in section.items():
            if isinstance(spec, dict) and isinstance(spec.get("face_map"), str):
                yield spec["face_map"], "/bodies/" + _pointer(body) + "/face_map", True


def _matches(raw: Any, pointer: str) -> list[Any]:
    values = [raw]
    for part in pointer[1:].split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        children = []
        for value in values:
            if part == "*" and isinstance(value, (dict, list)):
                children.extend(value.values() if isinstance(value, dict) else value)
            elif isinstance(value, dict) and part in value:
                children.append(value[part])
            elif isinstance(value, list) and len(part) <= len(str(len(value))) and re.fullmatch(r"0|[1-9][0-9]*", part) and int(part) < len(value):
                children.append(value[int(part)])
        values = children
    return values


def validate_catalog(root: Path, selection: Selection | Mapping[str, Any] | None = None,
                     *, capability_routes: Mapping[str, str] | None = None,
                     check_assets: bool = True) -> CatalogValidationResult:
    """Validate independent entries and, only on explicit request, lock selection.

    A lock is emitted only when its selected entries and transitive requirements
    are usable. Skipping asset/capability checks is reported as ``not_run``;
    coverage is always ``not_run`` because this API receives no IR.
    """
    root_path = Path(root)
    try:
        root = root_path.resolve()
    except (OSError, ValueError, RuntimeError) as exc:
        invalid = _Validator(root_path, check_assets)
        invalid.diag("MANIFEST_UNREADABLE", "schema", f"Catalog root could not be resolved: {exc}", hint="pick_file")
        return CatalogValidationResult(CATALOG_VALIDATION_SCHEMA, str(root_path), None,
                                       dict(invalid.phases), (), (), tuple(invalid.diagnostics), None)
    v = _Validator(root, check_assets)
    manifest_sha = None
    reports: list[EntryReport] = []
    resolved_selection = None

    def result():
        return CatalogValidationResult(CATALOG_VALIDATION_SCHEMA, str(root), manifest_sha,
                                       dict(v.phases), tuple(reports), tuple(v.assets),
                                       tuple(v.diagnostics), resolved_selection)

    v.phases["schema"] = "passed"
    try:
        data = v.manifest_path.read_bytes()
    except FileNotFoundError:
        v.diag("MANIFEST_NOT_FOUND", "schema", "catalog.json was not found", hint="pick_file")
        return result()
    except (OSError, ValueError) as exc:
        v.diag("MANIFEST_UNREADABLE", "schema", f"catalog.json could not be read: {exc}", hint="pick_file")
        return result()
    manifest_sha = hashlib.sha256(data).hexdigest()
    try:
        manifest = json.loads(data.decode("utf-8-sig"), parse_constant=lambda value: (_ for _ in ()).throw(ValueError(value)))
    except (UnicodeError, ValueError, RecursionError) as exc:
        v.diag("MANIFEST_JSON_INVALID", "schema", f"catalog.json is not valid JSON: {exc}")
        return result()
    fields = {"schema", "catalog_id", "catalog_version", "display_name", "entries", "default_selection", "annotations"}
    if not v.fields(manifest, fields, fields - {"default_selection", "annotations"}, ""):
        return result()
    for phase in ("identity", "payload", "reference", "constraint"):
        v.phases[phase] = "passed"
    v.phases["asset"] = "passed" if check_assets else "not_run"
    if manifest.get("schema") != CATALOG_MANIFEST_SCHEMA:
        v.diag("SCHEMA_UNSUPPORTED", "schema", "Unsupported Catalog manifest schema", "/schema")
    for name, pattern, code in (("catalog_id", ID_PATTERN, "ID_INVALID"), ("catalog_version", VERSION_PATTERN, "VERSION_INVALID")):
        if name in manifest and (not isinstance(manifest[name], str) or not pattern.fullmatch(manifest[name])):
            v.diag(code, "identity", f"Invalid {name}", "/" + name)
    v.string(manifest, "display_name", "", nonempty=True)
    v.annotations(manifest, "")
    entries = v.array(manifest, "entries", "")
    defaults = v.array(manifest, "default_selection", "")
    for i, ref in enumerate(defaults):
        v.ref_schema(ref, f"/default_selection/{i}")
    catalog_valid = not any(d.severity == "error" for d in v.diagnostics)
    indexed: dict[EntryKey, dict] = {}
    payloads: dict[EntryKey, tuple[Any, str | None, tuple[str, ...], Path | None]] = {}
    graph: dict[EntryKey, list[EntryKey]] = {}
    for i, raw in enumerate(entries):
        key = EntryKey(raw["kind"], raw["id"], raw["version"]) if isinstance(raw, dict) and all(isinstance(raw.get(name), str) for name in ("kind", "id", "version")) else None
        v.key = key
        valid = v.entry_schema(raw, f"/entries/{i}")
        if key is None:
            continue
        if key in indexed:
            v.diag("ENTRY_DUPLICATE", "identity", "Duplicate kind/id/version", f"/entries/{i}", hint="remove_entry")
            catalog_valid = False
            continue
        indexed[key] = raw
        graph[key] = []
        payloads[key] = (None, None, (), None)
        if not valid:
            v.blocked.add(key)
            continue
        payload = raw["payload"]
        if payload["format"] != KIND_SPECS[key.kind].payload_format:
            v.diag("PAYLOAD_SHAPE_INVALID", "payload", "Payload format disagrees with kind", f"/entries/{i}/payload/format")
            continue
        path = v.payload_path(payload, f"/entries/{i}/payload/locator")
        if path is not None:
            value, digest, labels = v.read_payload(path, key.kind, payload.get("sha256"), f"/entries/{i}/payload")
            payloads[key] = (value, digest, labels, path)
    v.key = None

    def resolve(ref: Mapping, pointer: str, *, selected: bool = False) -> EntryKey | None:
        kind, entry_id, version = ref.get("kind"), ref.get("id"), ref.get("version")
        candidates = [key for key in indexed if key.kind == kind and key.id == entry_id]
        if version is not None:
            matching = [key for key in candidates if key.version == version]
            if not matching:
                code = "REF_VERSION_MISMATCH" if candidates else "REF_UNDEFINED"
                v.diag("SELECTION_ENTRY_UNDEFINED" if selected else code, "selection" if selected else "reference", "No entry matches the requested reference", pointer, hint="choose_version")
                return None
            return matching[0]
        if len(candidates) != 1:
            code = "REF_AMBIGUOUS" if candidates else "REF_UNDEFINED"
            v.diag("SELECTION_ENTRY_UNDEFINED" if selected and not candidates else code, "selection" if selected else "reference", "Reference needs one unambiguous existing version", pointer, hint="choose_version")
            return None
        return candidates[0]

    for key, raw in indexed.items():
        v.key = key
        refs = raw.get("requires", [])
        if not isinstance(refs, (list, tuple)) or key.kind not in KIND_SPECS:
            continue
        for i, ref in enumerate(refs):
            if not isinstance(ref, Mapping):
                continue
            if not isinstance(ref.get("kind"), str) or ref.get("kind") not in KIND_SPECS[key.kind].may_require:
                v.diag("REF_KIND_NOT_ALLOWED", "reference", "This kind cannot require the referenced kind", f"/requires/{i}")
            target = resolve(ref, f"/requires/{i}")
            if target:
                graph[key].append(target)
    v.key = None
    # Iterative DFS also diagnoses prohibited-kind cycles; invalid dependencies
    # must not conceal a cycle or cause recursion failure on a large catalog.
    visited: set[EntryKey] = set()
    for start in graph:
        if start in visited:
            continue
        stack = [(start, iter(graph[start]))]
        active = {start}
        while stack:
            key, children = stack[-1]
            target = next(children, None)
            if target is None:
                stack.pop(); active.remove(key); visited.add(key)
            elif target in active:
                cycle = [node for node, _ in stack]
                for member in cycle[cycle.index(target):]:
                    if not any(d.code == "REF_CYCLE" and d.entry == member for d in v.diagnostics):
                        v.diag("REF_CYCLE", "reference", "Entry participates in a reference cycle", key=member)
            elif target not in visited:
                stack.append((target, iter(graph[target]))); active.add(target)
    for i, ref in enumerate(defaults):
        if isinstance(ref, Mapping):
            resolve(ref, f"/default_selection/{i}")

    for key, raw in indexed.items():
        v.key = key
        value, digest, labels, path = payloads[key]
        constraints = raw.get("constraints", [])
        if value is not None and isinstance(constraints, (list, tuple)):
            for i, constraint in enumerate(constraints):
                if not isinstance(constraint, Mapping) or not isinstance(constraint.get("pointer"), str) or not constraint["pointer"].startswith("/"):
                    continue
                # Invalid declarations were already diagnosed, never evaluate
                # them as if they were valid predicates.
                if constraint.get("rule") == "number_range":
                    if any(name in constraint and not _number(constraint[name]) for name in ("minimum", "maximum")):
                        continue
                    matches = _matches(value, constraint["pointer"])
                    ok = bool(matches) and all(_number(item) and ("minimum" not in constraint or item >= constraint["minimum"]) and ("maximum" not in constraint or item <= constraint["maximum"]) for item in matches)
                elif constraint.get("rule") == "one_of" and isinstance(constraint.get("allowed"), (list, tuple)):
                    matches = _matches(value, constraint["pointer"])
                    ok = bool(matches) and all(any(type(item) is type(allowed) and item == allowed or _number(item) and _number(allowed) and item == allowed for allowed in constraint["allowed"]) for item in matches)
                else:
                    continue
                if not ok:
                    v.diag("CONSTRAINT_VIOLATED", "constraint", "Declared constraint has no matches or a value violates it", constraint["pointer"], file=str(path))
        if path is not None and value is not None and key.kind in KIND_SPECS:
            nested_labels = v.assets_for(key, key.kind, value, path)
            if key.kind == "face_map_bundle":
                payloads[key] = (value, digest, tuple(sorted(nested_labels)), path)
    v.key = None

    def propagate():
        changed = True
        while changed:
            changed = False
            for key, targets in graph.items():
                if key not in v.blocked and any(target in v.blocked for target in targets):
                    v.diag("REF_DEPENDENCY_BLOCKED", "reference", "A required entry is blocked", key=key)
                    changed = True

    propagate()
    chosen: list[ResolvedItem] = []
    chosen_keys: list[EntryKey] = []
    if selection is not None:
        v.phases["selection"] = "passed"
        raw_selection = asdict(selection) if is_dataclass(selection) else selection
        if v.fields(raw_selection, {"schema", "catalog_id", "catalog_version", "items"}, {"schema", "catalog_id", "catalog_version", "items"}, "", "selection"):
            if raw_selection.get("schema") != CATALOG_SELECTION_SCHEMA:
                v.diag("SCHEMA_UNSUPPORTED", "selection", "Unsupported Selection schema", "/schema")
            for name in ("catalog_id", "catalog_version"):
                v.string(raw_selection, name, "", nullable=True, phase="selection")
                if raw_selection.get(name) is not None and raw_selection.get(name) != manifest.get(name):
                    v.diag("SELECTION_CATALOG_MISMATCH", "selection", f"Selection {name} differs from this Catalog", "/" + name)
            kinds = set()
            for i, item in enumerate(v.array(raw_selection, "items", "", phase="selection")):
                pointer = f"/items/{i}"
                if not v.fields(item, {"kind", "ref", "adhoc_locator"}, {"kind"}, pointer, "selection"):
                    continue
                kind = item.get("kind")
                v.choice(item, "kind", ENTRY_KINDS, pointer, "selection", "KIND_UNKNOWN")
                if not isinstance(kind, str) or kind not in KIND_SPECS:
                    continue
                if kind in kinds:
                    v.diag("SELECTION_KIND_DUPLICATE", "selection", "Only one item per kind may be selected", pointer)
                kinds.add(kind)
                ref, adhoc = item.get("ref"), item.get("adhoc_locator")
                if (ref is None) == (adhoc is None):
                    v.diag("SELECTION_INVALID", "selection", "Select exactly one ref or adhoc_locator", pointer)
                    continue
                if ref is not None:
                    start = len(v.diagnostics)
                    if not v.ref_schema(ref, pointer + "/ref", phase="selection", nullable_version=is_dataclass(selection)):
                        continue
                    if any(d.severity == "error" for d in v.diagnostics[start:]):
                        continue
                    if ref.get("kind") != kind:
                        v.diag("SELECTION_INVALID", "selection", "Item and reference kinds differ", pointer)
                        continue
                    key = resolve(ref, pointer + "/ref", selected=True)
                    if key is None:
                        continue
                    chosen_keys.append(key)
                    if indexed[key].get("status") == "retired":
                        v.diag("SELECTION_ENTRY_RETIRED", "selection", "Selected entry is retired", pointer, severity="warning", key=key)
                    value, digest, labels, path = payloads[key]
                    if digest is not None and path is not None:
                        chosen.append(ResolvedItem(kind, key, str(path), digest, False))
                else:
                    if not isinstance(adhoc, str) or not adhoc:
                        v.diag("FIELD_TYPE", "selection", "adhoc_locator must be a nonempty string", pointer + "/adhoc_locator")
                        continue
                    v.diag("ADHOC_PAYLOAD", "selection", "Selection uses a file outside Catalog version identity", pointer, severity="warning", hint="pick_file")
                    # A synthetic key is only diagnostic/asset ownership, never
                    # persisted as a Catalog identity in the selection lock.
                    v.key = EntryKey(kind, "adhoc", "unversioned")
                    path = v.payload_path({"locator": adhoc, "base": "absolute" if Path(adhoc).is_absolute() else "catalog_root"}, pointer + "/adhoc_locator")
                    if path is not None:
                        value, digest, _ = v.read_payload(path, kind, None, pointer + "/adhoc_locator")
                        if value is not None:
                            v.assets_for(v.key, kind, value, path)
                        if digest is not None and v.key not in v.blocked:
                            chosen.append(ResolvedItem(kind, None, str(path), digest, True))
                        else:
                            v.diag("SELECTION_ENTRY_BLOCKED", "selection", "Selected adhoc payload failed validation", pointer)
                    else:
                        v.diag("SELECTION_ENTRY_BLOCKED", "selection", "Selected adhoc locator is invalid", pointer)
                    v.key = None

    if capability_routes is not None:
        v.phases["capability"] = "passed"
        if selection is None:
            checks = [(key.kind, key) for key in indexed]
        else:
            # Requirements are validation prerequisites even though the public
            # lock describes explicitly selected files only.
            required = set(chosen_keys)
            pending = list(chosen_keys)
            while pending:
                for target in graph.get(pending.pop(), []):
                    if target not in required:
                        required.add(target)
                        pending.append(target)
            checks = [(key.kind, key) for key in indexed if key in required]
            checks.extend((item.kind, None) for item in chosen if item.adhoc)
        unknown = False
        for kind, key in checks:
            if kind not in KIND_SPECS:
                continue
            param = KIND_SPECS[kind].adapter_param
            level = capability_routes.get(param) if param is not None else None
            if level not in ("direct_proven", "template_catalog_only", "probe_only", "unsupported"):
                unknown = True
                v.diag("CAPABILITY_UNKNOWN_ROUTE", "capability", f"No explicit support level for adapter parameter {param!r}", severity="warning", key=key)
            elif level == "unsupported":
                v.diag("CAPABILITY_UNSUPPORTED", "capability", f"Adapter parameter {param!r} is unsupported", key=key)
            elif level != "direct_proven":
                unknown = True
                v.diag("CAPABILITY_LIMITED", "capability", f"Adapter parameter {param!r} has support level {level}; direct application is unproven", severity="warning", key=key)
        if unknown and v.phases["capability"] != "failed":
            v.phases["capability"] = "not_run"
    propagate()
    for key in chosen_keys:
        if key in v.blocked:
            v.diag("SELECTION_ENTRY_BLOCKED", "selection", "Selected entry or its requirements failed validation", key=key)
    if selection is not None and not catalog_valid:
        v.diag("SELECTION_INVALID", "selection", "Catalog identity or top-level schema is invalid")
    if selection is not None and v.phases["selection"] == "passed" and not any(d.severity == "error" and d.entry is None and d.phase == "capability" for d in v.diagnostics):
        # A failed adhoc capability check has no Catalog key; withhold the lock.
        if not any(item.key in v.blocked for item in chosen if item.key is not None):
            chosen.sort(key=lambda item: item.kind)
            resolved_selection = ResolvedSelection(tuple(chosen), sha256_json([asdict(item) for item in chosen]))
    for key in indexed:
        _, digest, labels, _ = payloads[key]
        reports.append(EntryReport(key, "blocked" if key in v.blocked else "usable", labels, digest))
    return result()
