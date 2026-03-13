Country=input("Enter your country: USA, Thailand, Malaysia, or Vietnam: ").lower()


if Country == "usa":
    currency="dollars"
    tax=0.8511
elif Country == "thailand":
    tax=0.03
    currency="baht"
elif Country == "malaysia":
    currency="ringgit"
    tax=0.22
elif Country == "vietnam":
    tax=0.000033
    currency="dong"
else :
    print("Please enter a valid country")
    exit()
Monthly_budget=input(f"Hi! Please enter your monthly budget in {currency}: ")
Monthly_budget=int(Monthly_budget)

continua="y"
while continua == "y":
    Expenses=input(f"Please enter your expenses in {currency}: ")
    Euro_price=float(Expenses)*tax
    Monthly_budget=int(Monthly_budget)-int(Expenses)
    print(f"This is your expenses in euro: {Euro_price} euro")
    print(f"The remaining of your monthly budget is: {Monthly_budget} {currency}")
    print("-------------------------------------------------------------------------------------------------------------")
    continua=input("Continue? (y/n): ").lower()






