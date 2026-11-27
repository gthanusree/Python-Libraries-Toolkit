"""JSON: storing and exchanging structured data.
Use case: configuration files and API data.
Built into Python; no installation needed.
"""
import json

student = {"name": "Thanusree", "course": "AI & ML", "year": 3}
json_text = json.dumps(student, indent=4)
print("JSON data:\n", json_text)
restored = json.loads(json_text)
print("Student course:", restored["course"])
