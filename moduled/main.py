from calculate_grade import calcualte_grade
from display_result import display_result
from get_student_data import get_student_data

name, score = get_student_data()
grade = calcualte_grade(score)
display_result(name, score, grade)