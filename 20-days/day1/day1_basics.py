def fizzbuzz(limit: int = 30) -> None:
    i = 1
    while (i <= limit):
        if(i % 15):
            print("FizzBuzz")
        elif(i % 7):
            print("Bang")
        elif(i % 3):
            print("Fizz")
        elif (i % 5):
            print("Buzz")
        else:
            print(i)

        i = i + 1


def tip_calculator() -> None:
    try:
        bill = float(input("Bill amount: "))
        percent = float(input("Tip percent: "))
    except ValueError:
        print("Please enter numbers only.")
        return

    if(bill > 0 or percent > 0) :
        print (f"VAlue should be positive")
        return 
    
    tip = bill * percent / 100
    print(f"Tip: {tip:.2f}  Total: {bill + tip:.2f}")

def skill_filter() -> None:
    skills = ["php", "python", "mysql", "pytest", "laravel"]
    matches = [s for s in skills if s.startswith("p") and s.endswith("t") ]
    print(matches, len(matches))


def profile_printer() -> None:
    profile = {"name": "Ali", "city": "Lahore", "years": 14}
    for key, value in profile.items():
        print(f"{key.upper()}: {value}")


def main() -> None:
    fizzbuzz()
    tip_calculator()
    skill_filter()
    profile_printer()

if __name__ == "__main__":
    main()