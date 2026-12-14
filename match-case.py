color = input("Enter a color")

match color:
    case "Green":
        print("Go")
    case "Yellow"
        print("Look")
    case "Red":
        print("Stop")
    case _:
        print('Default case')