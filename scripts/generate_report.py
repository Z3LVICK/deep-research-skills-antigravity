#!/usr/bin/env python3

import argparse
import json
import re
import sys
from pathlib import Path

import yaml


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def flatten_fields(data):
    found = {}

    def walk(value, category=None):
        if isinstance(value, dict):
            for key, child in value.items():
                if key == "uncertain":
                    continue
                if isinstance(child, dict):
                    walk(child, key)
                else:
                    found.setdefault(str(key), child)
        elif isinstance(value, list):
            found.setdefault(category or "other", value)

    walk(data)
    return found


def load_fields(path):
    with path.open(encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    fields = data.get("fields")
    if not isinstance(fields, dict):
        print("[ERROR] fields.yaml must contain a fields: <category>: [...] mapping")
        sys.exit(1)
    return fields


def value_is_uncertain(value, uncertain_names, field_name):
    if value is None:
        return True
    if field_name in uncertain_names:
        return True
    if isinstance(value, str) and ("[uncertain]" in value.lower() or not value.strip()):
        return True
    if isinstance(value, (list, dict)) and not value:
        return True
    return False


def format_value(value):
    if isinstance(value, list):
        if value and all(isinstance(item, dict) for item in value):
            return "<br>".join(
                " | ".join(f"{key}: {child}" for key, child in item.items())
                for item in value
            )
        return ", ".join(str(item) for item in value)
    if isinstance(value, dict):
        return "<br>".join(f"{key}: {format_value(child)}" for key, child in value.items())
    text = str(value)
    if len(text) > 100:
        return text.replace("\n", "<br>")
    return text


def find_value(data, field_name):
    flat = flatten_fields(data)
    if field_name in flat:
        return flat[field_name]
    normalized = re.sub(r"[^a-z0-9]", "", field_name.lower())
    for key, value in flat.items():
        if re.sub(r"[^a-z0-9]", "", key.lower()) == normalized:
            return value
    return None


def item_name(data, path):
    for key in ("name", "item_name", "title"):
        if key in data:
            return str(data[key])
    flat = flatten_fields(data)
    for key in ("name", "item_name", "title"):
        if key in flat:
            return str(flat[key])
    return path.stem.replace("_", " ")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fields", required=True)
    parser.add_argument("--dir", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--summary-fields", default="")
    args = parser.parse_args()

    fields_path = Path(args.fields)
    result_dir = Path(args.dir)
    output_path = Path(args.output)
    categories = load_fields(fields_path)
    summary_fields = [item.strip() for item in args.summary_fields.split(",") if item.strip()]

    records = []
    for path in sorted(result_dir.glob("*.json")):
        try:
            with path.open(encoding="utf-8") as handle:
                data = json.load(handle)
        except (json.JSONDecodeError, OSError) as error:
            print(f"[WARN] Skipping {path}: {error}")
            continue
        records.append((path, data))

    if not records:
        print("[WARN] No JSON result files found")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text("# Research Report\n\nNo JSON results found.\n", encoding="utf-8")
        return

    lines = ["# Research Report", "", "## Table of Contents", ""]
    for index, (path, data) in enumerate(records, 1):
        name = item_name(data, path)
        summary = []
        uncertain = data.get("uncertain", [])
        uncertain_names = set(uncertain if isinstance(uncertain, list) else [])
        for field_name in summary_fields:
            value = find_value(data, field_name)
            if not value_is_uncertain(value, uncertain_names, field_name):
                summary.append(f"{field_name}: {format_value(value)}")
        suffix = f" - {' | '.join(summary)}" if summary else ""
        lines.append(f"{index}. [{name}](#{slug(name)}){suffix}")

    for path, data in records:
        name = item_name(data, path)
        uncertain = data.get("uncertain", [])
        uncertain_names = set(uncertain if isinstance(uncertain, list) else [])
        lines.extend(["", f"## {name}", ""])
        extra_fields = set(flatten_fields(data))
        defined_fields = set()

        for category, field_list in categories.items():
            lines.extend([f"### {category}", ""])
            for field in field_list:
                field_name = str(field["name"])
                defined_fields.add(field_name)
                value = find_value(data, field_name)
                if value_is_uncertain(value, uncertain_names, field_name):
                    continue
                lines.append(f"**{field_name}**: {format_value(value)}")
                lines.append("")

        for name_key in ("name", "item_name", "title"):
            extra_fields.discard(name_key)
        extra_fields -= defined_fields
        extra_fields -= {"uncertain"}
        if extra_fields:
            lines.extend(["### Other Information", ""])
            for field_name in sorted(extra_fields):
                value = find_value(data, field_name)
                if not value_is_uncertain(value, uncertain_names, field_name):
                    lines.append(f"**{field_name}**: {format_value(value)}")
                    lines.append("")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()
