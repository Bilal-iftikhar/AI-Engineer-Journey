# Variables: no $, no semicolons, no declaration keyword
name = "Ali"
age = 38
price = 19.99
is_active = True          # capital T/F; None is PHP's null
nothing = None

print(name, age)          # echo
print(type(age))          # <class 'int'>

first, last = "Ali", "Khan"
full = f"{first} {last}"                 # f-string, like "{$first} {$last}"
print(full.upper(), full.lower(), len(full))
print(full.replace("Ali", "Ahmed"))
print("Khan" in full)                    # str_contains
print("a,b,c".split(","))                # explode
print("-".join(["a", "b", "c"]))         # implode
print("  hi  ".strip())                  # trim
print(full[0], full[-1], full[0:3])      # indexing and slicing (negative = from the end)

print(7 / 2)      # 3.5   (always float)
print(7 // 2)     # 3     (integer division)
print(7 % 2)      # 1
print(2 ** 10)    # 1024  (power)
print(10 == 10.0, 10 != 5)
# Logic uses words: and, or, not  (not &&, ||, !)

skills = ["php", "mysql", "laravel"]     # list  (indexed array)
skills.append("python")
print(skills[0], skills[-1], len(skills))

user = {"name": "Ali", "city": "Lahore", "email":"m.ali@gmail.com"} # dict  (associative array)
user["age"] = 38
print(user["name"], user.get("email", "n/a"))

def main() -> None:
    print("Hello from main")

if __name__ == "__main__":
    main()