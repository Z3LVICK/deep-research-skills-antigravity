---
name: research-deep
description: Research every item in an existing outline concurrently, write structured JSON, validate field coverage, and resume incomplete work safely. Use after a research outline and fields have been created.
---

# Research Deep

1. Locate `*/outline.yaml`, read the topic, items, execution settings, and `output_dir`.
2. Locate the companion `fields.yaml`.
3. Check existing JSON files in `output_dir`. Skip valid completed item files and report resumable failures.
4. Divide pending items into batches using `batch_size` and `items_per_agent`.
5. Invoke `web-researcher` subagents concurrently. Each subagent must receive:
   - The item name and full item metadata
   - The absolute or workspace-relative path to `fields.yaml`
   - The exact JSON output path
   - The instruction to use official and diverse sources
   - The instruction to mark unknown values with `[uncertain]`
6. Ask for human approval before starting each batch if the outline requires approval. Otherwise, stop for approval after the first batch when the user may want to revise scope or fields.
7. After each subagent writes JSON, run:

```bash
python scripts/validate_json.py -f {topic_dir}/fields.yaml -j {output_path}
```

8. Do not mark an item complete unless validation passes or its fields are explicitly optional.
9. Report completion, failures, uncertain items, and the output directory.

## JSON requirements

- Include every field defined in `fields.yaml`, unless marked `required: false`.
- Use flat keys or category dictionaries consistently.
- Mark unknown values exactly with `[uncertain]`.
- Add `uncertain` as an array listing uncertain field names.
- Preserve source URLs and dates in the relevant fields when available.
- Use English field values unless the user requested another language.
