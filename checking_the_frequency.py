dict1 = {"Codingal": 3, "is": 2, "best": 2, "for": 2, "coding": 1}

print("The original dictionary is:"+ str(dict1))

frequency = int(input("Enter a value to check frequencey of:"))

res = 0
for key in dict1:
    if dict1[key] == frequency:
        res =+ 1

print("The frequencey of the dictionary is:"+ str(res))