color = input("Enter the color : ")

match color:
    case "green":
        print("Go")
    case "red":
        print("Stop")
    case "yellow":
        print("Check")
    case _:
        print("Invalid color")
        