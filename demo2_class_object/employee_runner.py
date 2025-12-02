# from main_package import Employee
# from main_package import Calculator
from demo2_class_object.employee_module import Employee

Employee.company_name="SN"
Employee.company_location="India"

emp1=Employee()
emp2=Employee()

emp1.emp_id=101
# emp1.__emp_name="Saul"
emp1.emp_salary=9000
emp1.emp_performance="Excellent"

emp2.emp_id=102
# emp2.__emp_name="Kim"
emp2.emp_salary=8000
emp2.emp_performance="Good"

# print(emp1.emp_id)
# print(Employee.company_name)

emp2.display_employee_records()
emp1.display_employee_records()

Employee.print_author_name()

result= Employee.get_author_name()
print(result)


# emp2_name=emp2.get_name()
# print(emp2_name)
print(emp2.get_name)

print(type(emp1))

