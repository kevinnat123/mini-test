def gradingStudents(grades):
    final_grade = list()
    for grade in grades:
        modulus = grade % 5
        if modulus < 3 or grade < 38:
            final_grade.append(grade)
        else:
            final_grade.append(grade + (5 - modulus))
    return final_grade