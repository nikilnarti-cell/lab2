def calculate_wages(daily_wages,working_days,bonus=0):
    if daily_wages<0 or working_days<0:
        raise ValueError("values cannot be negative")
    return daily_wages * working_days + bonus
name=input("enter employee name:")
wage=int(input("enter daily wage:"))
days=int(input("enter working days:"))
total=calculate_wages(wage,days,bonus=0)
print("employee name:",name)
print("total wages:",total)
