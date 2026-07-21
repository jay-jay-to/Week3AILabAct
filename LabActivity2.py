def check_fast_lane(time, inv, prof_pass):

    if prof_pass == True:
        return "Fast lane certified"

    elif time < 10 and inv <= 3:
        return "Fast lane certified"

    else:
        return "Use regular line"


person_in_line = [
    {"person": "Johnree", "time": 8, "inv": 2, "prof_pass": False},
    {"person": "John Patrick", "time": 10, "inv": 1, "prof_pass": False},
    {"person": "Jashzel", "time": 14, "inv": 6, "prof_pass": False},
    {"person": "Jenson", "time": 22, "inv": 5, "prof_pass": True},
]
certified_persons = 0

print("Cafeteria Queue Assistant")
print()

for person in person_in_line:

    result = check_fast_lane(
        person["time"],
        person["inv"],
        person["prof_pass"]
    )

    print("Student:", person["person"])

    if result == "Fast lane certified":

        print(result)
        certified_persons = certified_persons + 1

    else:

        print(result)
        print("Time left:", person["time"])
        print("Please use the regular line.")

    print()

print("Total certified:", certified_persons)