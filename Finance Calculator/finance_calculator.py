def start_calculator():
    print("This calculator manages your finances \n")
    principal = float(input("What is your starting savings amount?"))
    deposit_amount = float(input("What is your monthly deposit amount?"))
    rate = float(input("What is your annual interest rate as a %?"))
    years = int(input("What is the number of years you are investing?"))

    try:
        monthly_rate = (rate / 100) / 12
        months = years * 12
        principal_growth = principal * ((1 + monthly_rate) ** months)

        try:
            deposit_growth =deposit_amount * (((1 + monthly_rate) ** months - 1) / monthly_rate)
        except:
            deposit_growth= deposit_amount*months

        total_saved = principal_growth + deposit_growth
        total_contibuted =  principal+ (deposit_amount* months)
        interest_earned = total_saved-total_contibuted
    except ValueError:
        print("You have entered something other than numbers!!")

    print("====================================================")
    print("\n                Your summary:")
    print(f"Total saved: {total_saved:,.2f}")
    print(f"Total contributed: {total_contibuted:,.2f}")
    print(f"Total interest earned: {interest_earned:,.2f}")
start_calculator()