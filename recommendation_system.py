items = {
    "Python Programming": {"category": "software", "level": "beginner"},
    "Web Development": {"category": "software", "level": "beginner"},
    "Data Structures": {"category": "software", "level": "intermediate"},
    "Machine Learning": {"category": "software", "level": "intermediate"},
    "Microcontrollers": {"category": "ece", "level": "advanced"},
    "Digital Electronics": {"category": "ece", "level": "advanced"},
    "Embedded Systems": {"category": "ece", "level": "advanced"},
    "Communication Systems": {"category": "ece", "level": "advanced"},
    "VLSI Design": {"category": "ece", "level": "advanced"}
}

level_map = {"beginner": 1, "intermediate": 2, "advanced": 3}

print("Enter your preferences:")
user_category = input("Preferred category (software/ece): ").lower()
user_level = input("Your level (beginner/intermediate/advanced): ").lower()

user_level_num = level_map.get(user_level, 1)

def calculate_score(item):
    score = 0
    if item["category"] == user_category:
        score += 2
    item_level_num = level_map[item["level"]]
    score += 1 / (1 + abs(user_level_num - item_level_num))
    return score

recommendations = []

for name, details in items.items():
    score = calculate_score(details)
    recommendations.append((name, score))

recommendations.sort(key=lambda x: x[1], reverse=True)

print("\nRecommended for you:\n")
for item, score in recommendations[:3]:
    print(f"{item} (Score: {round(score, 2)})")