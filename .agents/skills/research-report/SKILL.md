---
name: research-report
description: Convert validated deep research JSON files into a structured Markdown report with a table of contents and complete field coverage. Use after research-deep finishes.
---

# Research Report

1. Locate `*/outline.yaml` and read its topic and `output_dir`.
2. Inspect the companion `fields.yaml` and all JSON result files.
3. Ask the user which short numeric or metric fields should appear in the table of contents. Keep item name and anchors mandatory.
4. Run:

```bash
python scripts/generate_report.py \
  --fields {topic_dir}/fields.yaml \
  --dir {output_dir} \
  --output {topic_dir}/report.md \
  --summary-fields {comma-separated fields}
```

The script supports flat and nested JSON structures. It excludes `[uncertain]` values and the `uncertain` array from detailed output.
