def mortgage_calculator(amount, duration_years, annual_rate):

    number_of_payments = duration_years * 12

    if annual_rate == 0:
        monthly_payment = amount / number_of_payments
    else:

        monthly_rate = annual_rate / 100 / 12

        monthly_payment = amount * ((monthly_rate * ((1 + monthly_rate) ** number_of_payments)) / ((1 + monthly_rate) ** number_of_payments - 1))
    return monthly_payment

if __name__ == "__main__":
    print("Mortgage calculator")

    loan_amount = int(input("Enter loan amount: "))
    loan_years = int(input("Enter loan duration in years: "))
    annual_rate = float(input("Enter annual rate: "))

    result = mortgage_calculator(loan_amount, loan_years, annual_rate)

    print(f"Monthly payment for this loan is {result:.2f}€")


