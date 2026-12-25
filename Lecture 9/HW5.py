ids = [1, 2]
names = ["Mia", "Noah"]
marks = [None, 64]

while True:
  choice = int(input())

  if choice == 1:
    student_id = int(input())
    mark = int(input())
    if student_id in ids:
      if 0 <= mark <= 100:
        idx = ids.index(student_id)
        marks[idx] = mark
        print("Marks saved..")
      else:
        print("Invalid marks! Marks must be between 0 and 100.")
    else:
      print("Student not found..")

  elif choice == 2:
    student_id = int(input())
    if student_id in ids:
      idx = ids.index(student_id)
      print(f"{names[idx]}: {marks[idx]}")
    else:
      print("Student not found..")

  elif choice == 3:
    print("Exiting...")
    break

  else:
    print("Invalid choice! Try again...")

