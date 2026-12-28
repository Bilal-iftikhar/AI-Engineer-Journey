
count = 0
skills = ["php", "python", "mysql", "pytest", "laravel"]
for skill in skills:
    if(skill[0] == 'p'):
        print(skill)
        count = count + 1

print(f"total count with P letter : {count}")