---
name: research
description: Conduct preliminary structured research and create a human-approved outline with research items and field definitions. Use for academic surveys, benchmark studies, technology comparisons, market research, and due diligence.
---

# Research

Create a structured research plan for the user's topic.

## Workflow

1. Use the model's knowledge to propose:
   - A concise topic slug
   - A list of research items
   - A field framework grouped into categories
2. Ask the user to confirm:
   - Items to add or remove
   - Fields to add, remove, or rename
   - Time range, if recency matters
   - Existing field definitions to merge, if supplied
3. Optionally invoke the `web-researcher` subagent to verify and supplement the framework. The subagent must return candidates plus source URLs and must not write files.
4. Use the confirmed framework to create:
   - `{topic_slug}/outline.yaml`
   - `{topic_slug}/fields.yaml`

## Outline format

```yaml
topic: Research topic
items:
  - name: Example Item
    category: Category
    description: Why this item belongs in the research
execution:
  batch_size: 4
  items_per_agent: 2
  output_dir: ./results
```

Use an appropriate output directory relative to the topic folder. Ask the user before changing `batch_size` or `items_per_agent`.

## Fields format

```yaml
fields:
  Basic Information:
    - name: name
      description: Canonical item name
      detail_level: brief
    - name: release_date
      description: Official first release date
      detail_level: moderate
uncertain: []
```

`detail_level` must be `brief`, `moderate`, or `detailed`. Preserve optional fields with `required: false` only when intentional.

Before writing, show the proposed item and field counts. After writing, list the paths and tell the user to run `/research-add-items`, `/research-add-fields`, or `/research-deep`.
