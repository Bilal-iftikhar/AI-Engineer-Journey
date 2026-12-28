
count = 0
skills = ["php", "python", "mysql", "pytest", "laravel"]
for skill in skills:
    if(skill.startswith('p')):
        print(skill)
        count = count + 1

print(f"total count with P letter : {count}")