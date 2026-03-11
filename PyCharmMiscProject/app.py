Monthly_budget_euro=1000
Monthly_budget_dong=30000000
continua = "y"
while continua == "y":
    Groceries=input("Welcome to Vietnam! Enter price in dong: ")
    Monthly_budget_euro=Monthly_budget_euro
    Euro_price=float(Groceries) * 0.000033
    Monthly_budget_euro=Monthly_budget_euro - Euro_price
    Monthly_budget_dong=Monthly_budget_dong - int(Groceries)

    if Monthly_budget_euro <= 0:
        Monthly_budget_euro=0
        Monthly_budget_dong=0
        print("OUT OF BUDGET")
    print(f"Your budget is {Monthly_budget_euro} euro and {Monthly_budget_dong} dong")
    continua = input("Want to continue? y/n: ")





