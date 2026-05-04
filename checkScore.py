
def get_student_data():
    student_name = input("Your name: ")
    score = int(input("Your score: "))
    return student_name, score

def calcualte_grade(score):
    if score>=50:
        return "Passed"
    else:
        return "Failed"
    
def display_result(name, score, grade):
    print("-_-_-_-_-_-_-_-_-_-_-_-_-_")
    print("")
    print(f"Student name: {name}")
    print(f"Score: {score}")
    print(f"Grade: {grade}")

name, score=get_student_data()
display_result(name,score,calcualte_grade(score))
    

# if score>= 50:
#     print(f"{student_name} passed ")
# else:
#     print(f"{student_name} failed")