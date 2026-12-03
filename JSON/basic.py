import json

food_rating = {"organic dog food": 2, "human food": 10}

json.dumps(food_rating)
print(food_rating)

person = {
    "name": "Priya",
    "isTall": True,
    "hobbies": ["eating", "sleeping", "traveling"],
    "age": 8,
    "address": {"work": None, "home": ["India", "Delhi"]},
    "friends": [
        {"name": "Neha", "hobbies": ["eating", "sleeping", "reading"]},
        {"name": "Sneha", "hobbies": ["running", "swimming"]},
    ],
}

with open("basic.json", mode="w", encoding="utf-8") as write_file:
    json.dump(person, write_file)
