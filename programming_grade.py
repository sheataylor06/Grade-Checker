"""
Programmer: Shea Taylor 
Class: ENSC 201-01, Fall 2026 
Programming Assignment #6
12/4/26 
 
Description: 
This program will compute your grade in programming given the assignments you have completed
"""

def read_parameters(filename):
    parameters = {}
    with open(filename, "r", encoding="utf-8") as parameter_file:
        for line in parameter_file:
            line = line.strip()
            if not line:
                continue
            if ":" not in line:
                raise ValueError(f"Line must use 'Label: value' format.")
            key, value = line.split(":", maxsplit=1)
            parameters[key.strip()] = value.strip()
    return parameters


def check_params(parameters):
    valid = True
    Grade_wanted = parameters.get("Grade Wanted", 0).upper()
    if Grade_wanted not in ["A", "B", "C", "D", "F"]:
        print("Error: Please enter a valid wanted grade (A, B, C, D, F).")
        valid = False

    check_ins = int(parameters.get("Check Ins completed", 0))
    if check_ins < 0 or check_ins > 3:
        print("Error: Please enter a valid number of check-ins (0-3).")
        valid = False

    EAs = int(parameters.get("EA's completed", 0))
    if EAs < 0 or EAs > 12:
        print("Error: Please enter a valid number of EAs (0-12).")
        valid = False

    PAs = int(parameters.get("PA's completed", 0))
    if PAs < 0 or PAs > 8:
        print("Error: Please enter a valid number of PAs (0-8).")
        valid = False

    Quizzes = int(parameters.get("Quizzes fully completed", 0))
    if Quizzes < 0 or Quizzes > 8:
        print("Error: Please enter a valid number of quizzes (0-8).")
        valid = False

    return valid


def classify_grade(Grade_wanted, check_ins, EAs, PAs, Quizzes):
    if Grade_wanted == "A":
        if check_ins >= 3 and EAs >= 12 and PAs >= 8 and Quizzes >= 8:
            return True
        else:
            return {
                "check_ins": 3 - check_ins,
                "EAs": 12 - EAs,
                "PAs": 8 - PAs,
                "Quizzes": 8 - Quizzes
            }

    elif Grade_wanted == "B":
        if check_ins >= 3 and EAs >= 10 and PAs >= 7 and Quizzes >= 7:
            return True
        else:
            return {
                "check_ins": 3 - check_ins,
                "EAs": 10 - EAs,
                "PAs": 7 - PAs,
                "Quizzes": 7 - Quizzes
            }

    elif Grade_wanted == "C":
        if check_ins >= 3 and EAs >= 8 and PAs >= 6 and Quizzes >= 6:
            return True
        else:
            return {
                "check_ins": 3 - check_ins,
                "EAs": 8 - EAs,
                "PAs": 6 - PAs,
                "Quizzes": 6 - Quizzes
            }

    elif Grade_wanted == "D":
        if check_ins >= 3 and EAs >= 6 and PAs >= 5 and Quizzes >= 5:
            return True
        else:
            return {
                "check_ins": 3 - check_ins,
                "EAs": 6 - EAs,
                "PAs": 5 - PAs,
                "Quizzes": 5 - Quizzes
            }

    else:
        return True
        return {
            "check_ins": 3 - check_ins,
            "EAs": 0 - EAs,
            "PAs": 0 - PAs,
            "Quizzes": 0 - Quizzes
        }


def write_summary(Grade_wanted, check_ins, EAs, PAs, Quizzes):
    requirements_remaining = classify_grade(Grade_wanted, check_ins, EAs, PAs, Quizzes)
    with open("grade_summary.txt", "w") as summary_file:
        summary_file.write(f"Grade Wanted: {Grade_wanted}\n")
        summary_file.write(f"Check-ins completed: {check_ins}\n")
        summary_file.write(f"EA's completed: {EAs}\n")
        summary_file.write(f"PA's completed: {PAs}\n")
        summary_file.write(f"Quizzes fully completed: {Quizzes}\n")

        if requirements_remaining is True:
            summary_file.write(f"\nYou have achieved a {Grade_wanted} grade.\n")

        else:
            summary_file.write(f"\nIn order to achieve a {Grade_wanted} grade, you need to complete the following:\n")
            summary_file.write(f"You have {requirements_remaining['check_ins']} check-ins remaining\n")
            summary_file.write(f"You have {requirements_remaining['EAs']} EAs remaining\n")
            summary_file.write(f"You have {requirements_remaining['PAs']} PAs remaining\n")
            summary_file.write(f"You have {requirements_remaining['Quizzes']} quizzes remaining\n")


def main():
    parameters = read_parameters("grade_parameters.txt")
    if not check_params(parameters):
        return False

    requirements_remaining = classify_grade(
        parameters["Grade Wanted"].upper(),
        int(parameters["Check Ins completed"]),
        int(parameters["EA's completed"]),
        int(parameters["PA's completed"]),
        int(parameters["Quizzes fully completed"]),
    )
    write_summary(
        Grade_wanted=parameters["Grade Wanted"].upper(),
        check_ins=int(parameters["Check Ins completed"]),
        EAs=int(parameters["EA's completed"]),
        PAs=int(parameters["PA's completed"]),
        Quizzes=int(parameters["Quizzes fully completed"])
    )
    

    return True


if __name__ == "__main__":
    main()