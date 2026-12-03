day=int(input("enter a day"))
match day:
    case 1:
        print("sunday")
    case 2:
        print("monday")
    case 3:
        print("tuesday")
    case 4:
        print("wenesday")
    case 5:
        print("thursday")
    case 6:
        print("friday")
    case 7:
        print("saturday")

#extra if statements as guards
month = int(input("enter a value of month"))
day = int(input("enter a value of day"))
match day:
  case 1 | 2 | 3 | 4 | 5 if month == 4:
    print("A weekday in April")
  case 1 | 2 | 3 | 4 | 5 if month == 5:
    print("A weekday in May")
  case _:
    print("No match")