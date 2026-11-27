"""Collections: specialised container data types.
Use case: counting items and managing grouped data.
Built into Python; no installation needed.
"""
from collections import Counter, defaultdict

languages = ["Python", "Java", "Python", "C++", "Python", "Java"]
print("Language counts:", Counter(languages))

scores = defaultdict(list)
scores["Asha"].append(88)
scores["Asha"].append(94)
scores["Ravi"].append(81)
print("Grouped scores:", dict(scores))
