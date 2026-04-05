salary = float(input("Enter current salary:"))
years = int(input("Enter years of experience:"))
if years >= 10:
    new_salary = salary + (salary * 0.5)
    elif years >=5:
        new_salary = salary + (salary * 0.2)
        else:
            new_salary = salary
            print("New salary:", new_salary)
                    
