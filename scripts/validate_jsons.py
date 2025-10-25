import json
import os

# folders relative to the project directory
ROOT = os.path.dirname(__file__)
IMG_DIR = os.path.join(ROOT, "..", "images")
JSON_DIR = os.path.join(ROOT, "..", "json")
REPORT_DIR = os.path.join(ROOT, "..", "reports")

REQUIRED_KEYS = [
    "course_code",
    "course_title",
    "credits",
    "description",
    "discipline",
    "prerequisites",
    "corequisites"
]

# create reports folder if missing
os.makedirs(REPORT_DIR, exist_ok=True)

errors = []

# 1️⃣ check each course JSON file
for file in os.listdir(JSON_DIR):
    if not file.lower().endswith(".json"):
        continue

    path = os.path.join(JSON_DIR, file)
    try:
        data = json.load(open(path, "r", encoding="utf-8"))
    except Exception as e:
        errors.append(f"{file}: invalid JSON ({e})")
        continue

    # check required fields
    for key in REQUIRED_KEYS:
        if key not in data:
            errors.append(f"{file}: missing key '{key}'")

    # check data types
    if not isinstance(data.get("credits", 0), int):
        errors.append(f"{file}: 'credits' must be an integer")
    for k in ["prerequisites", "corequisites"]:
        if not isinstance(data.get(k, []), list):
            errors.append(f"{file}: '{k}' must be a list")

# 2️⃣ write the results
report_path = os.path.join(REPORT_DIR, "validation_report.txt")
with open(report_path, "w", encoding="utf-8") as f:
    if errors:
        f.write("FOUND PROBLEMS:\n")
        f.write("\n".join(errors))
    else:
        f.write("ALL GOOD ✅")

print("Validation finished — check reports/validation_report.txt")
