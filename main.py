print("welcome to fitlife")

name = input("member name: ")
age = int(input("age: "))
weight = float(input("weight (kg): "))
height = float(input("height (cm): "))

goal = input("goal (lose/gain/maintain): ").lower()

# حساب الـ BMI مع تحويل الطول إلى متر
bmi = weight / (height / 100) ** 2
bmi = round(bmi, 1)

# تحديد حالة الوزن بناءً على الـ BMI
if bmi < 18.5:
    bmi_status = "underweight"

elif bmi < 25:
    bmi_status = "normal"

elif bmi < 30:
    bmi_status = "overweight"

else:
    bmi_status = "obese"

# تحديد البرنامج التدريبي بناءً على العمر والهدف
if age < 40 and goal == "lose":
    plan = "high intensity cardio"
    sessions = 5

elif age < 40 and goal == "gain":
    plan = "strength training"
    sessions = 4

elif age >= 40 and age < 60:
    plan = "balanced wellness program"
    sessions = 3

else:
    plan = "general fitness program"
    sessions = 3

#حساب التكلفة الشهريه

base_price=350

session_price=25

total_cost=base_price+(session_price*sessions*4)

if bmi_status =="normal":
    discount=total_cost*0.15
    total_cost = total_cost - discount

    discount_msg = f"15% wellness discount: -{discount}) SAR"
else:
    discount_msg = "No discount applied."


















# طباعة النتائج النهائية للمستخدم
print()
print("=" * 45)
print(f" Member Report: {name}")
print("=" * 45)

print(f" Age             : {age} years")
print(f" BMI             : {bmi:.2f} ({bmi_status})")
print(f" Recommended Plan: {plan}")
print(f" Weekly Sessions : {sessions}")

print("-" * 45)

print(f" {discount_msg}")
print(f" Monthly Fee     : {total_cost:.2f} SAR")

print("=" * 45)
print(" Stay healthy and consistent!")
print("=" * 45)