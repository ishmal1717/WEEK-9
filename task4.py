try:
    student = {"name": "Ali", "age": 20}
    print(student["grade"])
except KeyError:
    print("Error: Key not found in dictionary")