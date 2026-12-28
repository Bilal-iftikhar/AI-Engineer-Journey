skills = ["php", "mysql", "laravel"]     # list  (indexed array)
skills.append("python")
user = {"name": "Ali", "city": "Lahore", "email":"m.ali@gmail.com"} # dict  (associative array)
user["age"] = 38
score = 72

if score >= 90:
    grade = "A"
elif score >= 70:          # elif, not "else if"
    grade = "B"
else:
    grade = "C"

for skill in skills:                    # foreach
    print(skill)

for i in range(5):                      # 0..4
    print(i)

for i, skill in enumerate(skills):      # index + value together
    print(i, skill)

for key, value in user.items():         # foreach ($user as $k => $v)
    print(key, value)

count = 0
while count < 3:
    count += 1                          # no ++ in Python