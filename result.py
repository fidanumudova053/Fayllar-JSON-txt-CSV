import json
from grades import get_grade
with open("students.json", "r", encoding="utf-8") as file:
    students = json.load(file)
subjects = ["riyaziyyat", "fizika", "informatika"]
group_scores = {}
subject_highest = {}
for student in students:
    name = student["ad"]
    group = student["qrup"]
    scores = student["ballar"]
    valid_scores = []
    print("\nTələbə:", name)
    for subject in subjects:
        score = scores[subject]
        if isinstance(score, (int, float)) and not isinstance(score, bool):
            valid_scores.append(score)
            print(subject, ":", score)
            if subject not in subject_highest or score > subject_highest[subject][0]:
                subject_highest[subject] = (score, name)
        else:
            print(name, "—", subject, ": bal düzgün deyil")
    if valid_scores:
        average = sum(valid_scores) / len(valid_scores)
        print("Orta bal:", round(average, 2))
        print("Qiymət:", get_grade(round(average)))
        if group not in group_scores:
            group_scores[group] = []
        group_scores[group].extend(valid_scores)
print("\nFənlər üzrə ən yüksək ballar:")
for subject, result in subject_highest.items():
    print(subject, ":", result[0], "-", result[1])
print("\nQruplar üzrə orta ballar:")
for group, scores in group_scores.items():
    average = sum(scores) / len(scores)
    print(group, ":", round(average, 2))