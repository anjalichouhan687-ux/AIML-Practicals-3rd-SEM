# Practical 14: University Course Advisory System

courses = {
    "Machine Learning":   {"math", "python", "data"},
    "Web Development":    {"design", "javascript", "html"},
    "Cyber Security":     {"networking", "linux", "security"},
    "Data Science":       {"data", "statistics", "python"},
    "Mobile App Dev":     {"java", "design", "apps"},
}

def recommend(interests):
    scores = []
    for course, skills in courses.items():
        match = len(skills & interests)
        if match > 0:
            scores.append((match, course))
    return sorted(scores, reverse=True)

text = input("Enter your interests/skills (comma separated, e.g. python, data): ")
interests = {word.strip().lower() for word in text.split(",")}

result = recommend(interests)
if result:
    print("\nRecommended electives:")
    for score, course in result:
        print(f"- {course} (matched {score})")
else:
    print("No matching course found.")
