# Tip calculator: ask for a bill amount and tip percent, 
# print the tip and total to 2 decimals (f"{value:.2f}"). 
# Handle invalid input with try/except.

billAmount = input("Enter a Bill Amount: ")
tip = input("Enter a Tip amount: ")
try:
    number = int(billAmount)
    number = int(tip)
except ValueError:
    print("Not a valid number")
else:
    # f"balance={self.balance:.2f})"
    print(f"2decimal Value={float(billAmount):.2f} - {float(tip):.2f}")