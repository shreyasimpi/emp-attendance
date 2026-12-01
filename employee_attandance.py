def attendance(name,percentage,salary):
  name = input("Enter employee name:")
  working_days = int(input("Ennter no. of working days:"))
  attended = int(input("Enter Attended days:"))
  salary = float(input("Enter employee Salary:"))
  percentage =(working_days/attended)*100
  if percentage >= 75:
    result = salary + 10000
    print("Bonus of Rs.10000",result)
  else:
    return 'Not eligible'
  print("Name:",name)
  print("Employee attended days:",attended)
  print("Salary:",salary)
  print("Eligiblity:",percentage)