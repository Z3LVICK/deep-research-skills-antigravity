# Deep Research Skills for Antigravity

An Antigravity adaptation of the [Deep Research Skills](https://github.com/Weizhena/Deep-Research-skills) workflow.

It provides a two-phase human-in-the-loop research workflow:

1. Generate and approve an outline with research items and field definitions.
2. Research each item with concurrent subagents, validate JSON, and generate a Markdown report.

## Install

### Quick start: use as your Antigravity workspace

Clone this repository, install the Python dependency, and start Antigravity from the cloned folder. This works in both the CLI and the app:

```bash
git clone https://github.com/Z3LVICK/deep-research-skills-antigravity.git
cd deep-research-skills-antigravity
python -m pip install pyyaml
agy
```

In the Antigravity app, clone the repository, then open the cloned `deep-research-skills-antigravity` folder as a project. The skills and research subagent are discovered from `.agents/`; the helper scripts are available in `scripts/`.

### Install into an existing workspace

If you want to keep using a different project as your workspace, clone this repository and copy its `.agents` and `scripts` contents into that project's root.

**Windows PowerShell** (run from the cloned repository):

```powershell
$workspace = "C:\path\to\your\project"
$package = (Get-Location).Path
New-Item -ItemType Directory -Force "$workspace\.agents", "$workspace\scripts" | Out-Null
Copy-Item -Recurse -Force "$package\.agents\*" "$workspace\.agents\"
Copy-Item -Recurse -Force "$package\scripts\*" "$workspace\scripts\"
python -m pip install pyyaml
Set-Location $workspace
agy
```

**macOS/Linux** (run from the cloned repository):

```bash
WORKSPACE="/path/to/your/project"
PACKAGE="$PWD"
mkdir -p "$WORKSPACE/.agents" "$WORKSPACE/scripts"
cp -R "$PACKAGE/.agents/." "$WORKSPACE/.agents/"
cp -R "$PACKAGE/scripts/." "$WORKSPACE/scripts/"
python -m pip install pyyaml
cd "$WORKSPACE"
agy
```

For the UI, open the target workspace folder in the Antigravity app after copying the files. If you use global skills instead, Antigravity supports `%USERPROFILE%\.gemini\config\skills\` and `%USERPROFILE%\.gemini\config\agents\`; the CLI also discovers skills under `%USERPROFILE%\.gemini\antigravity-cli\skills\` and `%USERPROFILE%\.gemini\skills\`. Global skill installation does not install the helper scripts, so keep `scripts/` in each project where you run the workflow.

## Slash commands

| Command | Description |
|---|---|
| `/research <topic>` | Create an outline and field definitions |
| `/research-add-items` | Expand or remove research items |
| `/research-add-fields` | Expand or change field definitions |
| `/research-deep` | Research and validate items concurrently |
| `/research-report` | Generate `report.md` |

## Example

```text
/research AI coding assistants
```

Approve the proposed items and fields, then run:

```text
/research-deep
/research-report
```

## Files

- `.agents/skills/<skill>/SKILL.md`: Antigravity skill definitions
- `.agents/agents/web-researcher.md`: concurrent web research subagent
- `scripts/validate_json.py`: field coverage validator
- `scripts/generate_report.py`: Markdown report generator
