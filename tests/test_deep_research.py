import json
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate_json.py"
REPORTER = ROOT / "scripts" / "generate_report.py"


def run():
    with tempfile.TemporaryDirectory() as temp_dir:
        temp = Path(temp_dir)
        fields = temp / "fields.yaml"
        fields.write_text(
            "fields:\n"
            "  Basic Information:\n"
            "    - name: name\n"
            "      description: Name\n"
            "      detail_level: brief\n"
            "    - name: release_date\n"
            "      description: Release date\n"
            "      detail_level: moderate\n"
            "uncertain: []\n",
            encoding="utf-8",
        )
        result = temp / "Example.json"
        result.write_text(
            json.dumps({"name": "Example", "release_date": "[uncertain]", "uncertain": ["release_date"]}),
            encoding="utf-8",
        )
        validated = subprocess.run(
            [sys.executable, str(VALIDATOR), "-f", str(fields), "-j", str(result)],
            capture_output=True,
            text=True,
        )
        if validated.returncode != 0:
            raise AssertionError(validated.stdout + validated.stderr)

        report = temp / "report.md"
        generated = subprocess.run(
            [
                sys.executable,
                str(REPORTER),
                "--fields",
                str(fields),
                "--dir",
                str(temp),
                "--output",
                str(report),
                "--summary-fields",
                "name",
            ],
            capture_output=True,
            text=True,
        )
        if generated.returncode != 0:
            raise AssertionError(generated.stdout + generated.stderr)
        report_text = report.read_text(encoding="utf-8")
        if "## Example" not in report_text or "**release_date**" in report_text:
            raise AssertionError(report_text)


if __name__ == "__main__":
    run()
    print("Deep research scripts passed")
