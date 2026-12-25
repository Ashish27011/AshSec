
import json
from pathlib import Path



def generate_json_report(data, filename="ashsec_report.json"):

    
    project_directory = Path(__file__).resolve().parent.parent
    report_directory = project_directory / "reports"

    report_directory.mkdir(exist_ok=True)

    report_path = report_directory / filename

    try:
        with open(report_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        return {
            "status": "success",
            "file": str(report_path)
        }

    except (OSError, TypeError, ValueError) as error:
        return {
            "status": "failed",
            "error": str(error)
        }
