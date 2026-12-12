import json
from grades import get_grade
with open("students.json", "r", encoding="utf-8") as file:
    students = json.load(file)
report = []
for student in students:
    name = student["ad"]
    scores = student["ballar"]
    valid_scores = []
    for score in scores.values():
        if isinstance(score, (int, float)) and not isinstance(score, bool):
            valid_scores.append(score)
    if valid_scores:
        average = round(sum(valid_scores) / len(valid_scores), 2)
        grade = get_grade(average)
        if average < 51:
            status = "kəsildi"
        else:
            status = "keçdi"
        report.append({
            "ad": name,
            "orta_bali": average,
            "qiymət": grade,
            "status": status
        })
report.sort(key=lambda student: student["orta_balı"], reverse=True)
with open("report.json", "w", encoding="utf-8") as file:
    json.dump(report, file, ensure_ascii=False, indent=2)
with open("report.json", "r", encoding="utf-8") as file:
    result = json.load(file)
passed = sum(1 for student in result if student["status"] == "keçdi")
print("Hesabatda", len(result), "tələbə var,", passed, "-ü keçdi.")