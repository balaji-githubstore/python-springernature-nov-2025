class Employee:
    # static variable or class variable
    company_name = None
    company_location = None
    __slots__ = ["emp_id", "_Employee__emp_name", "emp_salary", "emp_performance"]
    # Constructor - gets called whenever object is created; we are using it to initialize non-static variable
    def __init__(self):
        # non-static variable or instance variable
        print("Launch Browser")
        self.emp_id = None
        self.__emp_name = None
        self.emp_salary = None
        self.emp_performance = None

    # non-static methods
    def display_employee_records(self):
        print(self.emp_id)
        print(self.__emp_name)
        print(self.emp_salary)
        print(self.emp_performance)
        print(Employee.company_name)
        print(Employee.company_location)
        print("-" * 50)

    @staticmethod
    def print_author_name():
        print("Balaji Dinakaran")

    @staticmethod
    def get_author_name():
        return "Balaji Dinakaran"

    # get - read
    @property
    def get_name(self):
        return self.__emp_name


    # set - write
    # def set_name(self, name):
    #     if len(name) > 0:
    #         self.__emp_name = name
    #     else:
    #         print("invalid name")
