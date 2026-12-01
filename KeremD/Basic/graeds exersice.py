def grade_calculator(grade):
    # a funciton that sorts the grades (failed, normal, excellent)
    if grade < 55:
        print(f"grade: {grade}, failed")
        return grade
    # here grades that bellow 55 are failed and prints them
    elif grade >= 55 and grade < 90:
        new_grade = grade + 10
        print(f"grade: {new_grade}, normal")
        return new_grade
    #grades between 55 and 90 are normal and prints them
    elif grade >= 90:
        new_grade_excellent = grade + 15
        print(f"grade: {new_grade_excellent}, excellent")
        return new_grade_excellent
    #grades higher than 90 are excellent and prints them


def average(grades):
    # a function that does a average to all the new grade
    av_grades = 0
    for grade in grades:
        av_grades += grade
    return av_grades / len(grades)


new_grades = []

grades = [12, 75, 98]

for grade in grades:
    # all the grades go threw the function (average)
    new_grade = grade_calculator(grade)
    new_grades.append(new_grade)

print("final average:", average(new_grades))
print("end of the code")