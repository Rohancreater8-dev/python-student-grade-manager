Dict = {
      "Raju" : { "marks" : 90 , "grade": "A" },
      "Priya" : {"marks" : 75 , "grade": "B"}
}

print("Choose option")
print("1. Add student name + marks")
print("2. View student")
print("3. Veiw all")
print("4. Calculate average")
print("5. Exit\n")

while True:
    num = int(input("\nEnter your choice: "))

    if num == 1:
        b = input("Write student name: ")
        c = int(input("Write marks: "))
        mark_key = "marks"

        if b not in Dict:
            Dict[b] = {}

        Dict[b][mark_key] = c

        if c >= 80:
            Dict[b]["grade"] = "A"
        elif c >= 70:
            Dict[b]["grade"] = "B"
        elif c >= 60:
            Dict[b]["grade"] = "C"
        else:
            Dict[b]["grade"] = "D"

        print(f"{b} : {Dict[b]}")
        continue

    if num == 2:
        d = input("Type student name: ")
        if d in Dict:
            print(f"{d} : {Dict[d]}")
        else:
            print("Student not found")
        continue

    if num == 3:
        for key, value in Dict.items():
            print(f"{key} : {value}")
        continue

    if num == 4:
        print("Lets calculate average")
        marks = int(input("Write total marks: "))
        subjects = int(input("no. of subjects: "))
        average = marks / subjects
        print(f"Average: {average : .2f}")
        continue

    if num == 5:
        break

print("\nThanks for using grade calculator")
