# Deep Research Skills for Antigravity

An Antigravity adaptation of the [Deep Research Skills](https://github.com/Weizhena/Deep-Research-skills) workflow.

It provides a two-phase human-in-the-loop research workflow:

1. Generate and approve an outline with research items and field definitions.
2. Research each item with concurrent subagents, validate JSON, and generate a Markdown report.

## Install

### Antigravity CLI

First install the separate Antigravity CLI. On Windows PowerShell, use the [official installer](https://antigravity.google/docs/getting-started#antigravity-cli):

```powershell
irm https://antigravity.google/cli/install.ps1 | iex
```

Close and reopen PowerShell, then verify the CLI is on PATH:

```powershell
agy --version
```

Now clone this repository, install its Python dependency, and launch the CLI from the repository folder:

```powershell
git clone https://github.com/Z3LVICK/deep-research-skills-antigravity.git
Set-Location deep-research-skills-antigravity
python -m pip install -r requirements.txt
python -c "import yaml; print('PyYAML', yaml.__version__)"
agy
```

On macOS/Linux, install the CLI with the [official installer](https://antigravity.google/docs/getting-started#antigravity-cli), then clone and launch:

```bash
curl -fsSL https://antigravity.google/cli/install.sh | bash
git clone https://github.com/Z3LVICK/deep-research-skills-antigravity.git
cd deep-research-skills-antigravity
python3 -m pip install -r requirements.txt
python3 -c "import yaml; print('PyYAML', yaml.__version__)"
agy
```

If PowerShell says `agy` is not recognized after installation, open a new terminal window. The installer places the binary in `%LOCALAPPDATA%\agy\bin`; you can verify it directly with `& "$env:LOCALAPPDATA\agy\bin\agy.exe" --version`.

### Antigravity app (UI)

No `agy` command or CLI install is needed for the desktop app. Clone the repository and install the dependency:

```powershell
git clone https://github.com/Z3LVICK/deep-research-skills-antigravity.git
Set-Location deep-research-skills-antigravity
python -m pip install -r requirements.txt
python -c "import yaml; print('PyYAML', yaml.__version__)"
```

In the Antigravity app, click **New Project** → **Add Folder**, select the cloned `deep-research-skills-antigravity` folder, and create the project. Start a conversation in that project and run `/research <topic>`. Antigravity discovers skills and the research subagent from `.agents/`; helper scripts are in `scripts/`.

`requirements.txt` installs the **PyYAML** distribution. Its Python import name is `yaml`. Install it in the same Python environment where the scripts will run. On Windows, if `python` is not recognized, use `py -m pip install -r requirements.txt` and verify with `py -c "import yaml; print(yaml.__version__)"`.

### Install into an existing workspace

If you want to keep using a different project as your workspace, clone this repository and copy its `.agents` and `scripts` contents into that project's root.

**Windows PowerShell** (run from the cloned repository):

```powershell
$workspace = "C:\path\to\your\project"
$package = (Get-Location).Path
New-Item -ItemType Directory -Force "$workspace\.agents", "$workspace\scripts" | Out-Null
Copy-Item -Recurse -Force "$package\.agents\*" "$workspace\.agents\"
Copy-Item -Recurse -Force "$package\scripts\*" "$workspace\scripts\"
Copy-Item -Force "$package\requirements.txt" "$workspace\requirements.txt"
python -m pip install -r "$workspace\requirements.txt"
python -c "import yaml; print('PyYAML', yaml.__version__)"
```

**macOS/Linux** (run from the cloned repository):

```bash
WORKSPACE="/path/to/your/project"
PACKAGE="$PWD"
mkdir -p "$WORKSPACE/.agents" "$WORKSPACE/scripts"
cp -R "$PACKAGE/.agents/." "$WORKSPACE/.agents/"
cp -R "$PACKAGE/scripts/." "$WORKSPACE/scripts/"
cp "$PACKAGE/requirements.txt" "$WORKSPACE/requirements.txt"
python -m pip install -r "$WORKSPACE/requirements.txt"
python -c "import yaml; print('PyYAML', yaml.__version__)"
```

After copying, either open `$workspace` as a project in the Antigravity app or run `agy` from that folder if the CLI is installed. If you use global skills instead, Antigravity supports `%USERPROFILE%\.gemini\config\skills\` and `%USERPROFILE%\.gemini\config\agents\`; the CLI also discovers skills under `%USERPROFILE%\.gemini\antigravity-cli\skills\` and `%USERPROFILE%\.gemini\skills\`. Global skill installation does not install the helper scripts, so keep `scripts/` in each project where you run the workflow.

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
- `requirements.txt`: Python dependencies, including PyYAML
- `scripts/validate_json.py`: field coverage validator
- `scripts/generate_report.py`: Markdown report generator
