student_data = {"id1": {"name": "Sara", "class":"V", "subject_integration": "english, math, science"},"id2": {"name": "Arjun", "class": "V", "subject_integration": "english, math, science"}, "id3": {"name": "Sara", "class": "V", "subject_integration": "english, math, science"}, "id4": {"name": "Surya", "class":"V", "subject_integration": "english, math, science"}}

result = {}
seen_keys = []

for student_data, details in student_data.items():
    unique_keys = details["name"], details["class"], details["subject_integration"]

    if unique_keys not in seen_keys:
        seen_keys.append(unique_keys)
        result[student_data] = details
    
for k,v in result.items():
    print(k,":", v)
    



