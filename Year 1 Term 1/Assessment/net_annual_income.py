def net_annual_income(gross_salary):
    tax = 0
    net_income = gross_salary

    personal_allowance = 12570
    basic_rate_limit = 50270
    higher_rate_limit = 125140

    if gross_salary <= personal_allowance:
        return tax, net_income
    
    elif gross_salary <= basic_rate_limit:
        tax = (gross_salary - personal_allowance) * 0.2
        net_income -= tax
        return tax, net_income

    elif gross_salary <= higher_rate_limit:
        tax = (basic_rate_limit  - personal_allowance) * 0.2
        tax += (gross_salary - basic_rate_limit) * 0.4
        net_income -= tax
        return tax, net_income

    elif gross_salary > higher_rate_limit:
        tax = (basic_rate_limit  - personal_allowance) * 0.2
        tax += (higher_rate_limit - basic_rate_limit) * 0.4
        tax += (gross_salary - higher_rate_limit) * 0.45
        net_income -= tax
        return tax, net_income


gross_salary = int(input("Please enter your yearly salary: "))

net_annual_income = net_annual_income(gross_salary)

print("Total tax:", "£",net_annual_income[0], "\nNet income:", "£",net_annual_income[1])