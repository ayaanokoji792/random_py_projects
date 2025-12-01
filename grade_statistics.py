points = []
exercises = []
while True:
    a = input("Exam points and exercises completed:")
    if a == "":
        break 
    pointset = a.split()
    points.append(pointset[0])
    exercises.append(pointset[1])
    points = [int(i) for i in points]
    exercises = [int(i) for i in exercises]

total = []
grade_set = []

def grade(list_1,list_2):
    l = len(list_1)
    for i in range (0,l):
        j = list_1[i]+ int(list_2[i]/10)
        if list_1[i] < 10:
            j = 0
        total.append(j)
    return total

def final_grade(x):
    for i in x:
        if i <= 14:
            g = 0
        elif 15 <= i <= 17:
            g = 1
        elif 18 <= i <= 20:
            g = 2
        elif 21 <= i <= 23:
            g = 3 
        elif 24 <= i <= 27:
            g = 4
        elif 28 <= i <= 30:
            g = 5
        grade_set.append(g)
    return grade_set

print("Statistics:")
total_1 = []
def grade_1(list_1,list_2):
    l = len(list_1)
    for i in range (0,l):
        j = list_1[i]+ int(list_2[i]/10)
        total_1.append(j)
    return total_1
t = grade_1(points,exercises)
print("Points average:", end=" ")
print(sum(t)/len(t))
print("Pass percentage:", end=" ")
t_1 = grade(points,exercises)
grades = final_grade(t_1)
f = grades.count(0)
p = len(grades) - f
p_percentage = f"{p*100/len(grades):.1f}"
print(p_percentage)
print("Grade distribution:")
for i in range(5,-1,-1):
    print(f"{i}: {"*"*grades.count(i)}")



