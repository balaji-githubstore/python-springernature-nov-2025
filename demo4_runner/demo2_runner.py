import main_package

emp1=main_package.Employee()
emp1.emp_id=1022
print(emp1.emp_id)

emp1.display_employee_records()

main_package.Employee.print_author_name()