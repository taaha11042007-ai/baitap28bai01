from abc import ABC, abstractmethod


class BaseEmployee(ABC):

    company_name = "Rikkei Education"
    base_salary_rate = 3000000


    def __init__(self, employee_id, name):

        self.__working_hours = 0
        self.employee_id = employee_id
        self.name = name


    @property
    def working_hours(self):
        return self.__working_hours



    def add_hours(self, hours):

        if hours <= 0:
            raise ValueError(
                "Giờ làm phải lớn hơn 0"
            )

        self.__working_hours += hours



    @property
    def name(self):
        return self.__name



    @name.setter
    def name(self, value):

        self.__name = value.strip().upper()



    @abstractmethod
    def calculate_salary(self):
        pass



    @abstractmethod
    def update_kpi(self, value):
        pass



    def __add__(self, other):

        if not isinstance(other, BaseEmployee):
            return NotImplemented

        return (
            self.working_hours
            +
            other.working_hours
        )



    def __lt__(self, other):

        if not isinstance(other, BaseEmployee):
            return NotImplemented

        return (
            self.working_hours
            <
            other.working_hours
        )



    @staticmethod
    def validate_employee_code(code):

        return (
            code.startswith("RKE")
            and len(code) == 10
        )



    @classmethod
    def update_salary_rate(cls, new_rate):

        cls.base_salary_rate = new_rate






class Lecturer(BaseEmployee):

    def __init__(self, employee_id, name):

        super().__init__(
            employee_id,
            name
        )

        self.teaching_slots = 0



    def conduct_class(self):

        self.teaching_slots += 1
        self.add_hours(2)



    def calculate_salary(self):

        return (
            self.working_hours
            *
            self.base_salary_rate
            +
            self.teaching_slots * 500000
        )



    def update_kpi(self, value):

        print(
            f"Lecturer KPI +{value}%"
        )







class AdmissionStaff(BaseEmployee):

    def __init__(self, employee_id, name):

        super().__init__(
            employee_id,
            name
        )

        self.revenue = 0



    def calculate_salary(self):

        return (
            self.working_hours
            *
            self.base_salary_rate
            +
            self.revenue * 0.05
        )



    def update_kpi(self, value):

        if value <= 0:
            raise ValueError(
                "Doanh số không hợp lệ"
            )

        self.revenue += value






class HybridManager(
    Lecturer,
    AdmissionStaff
):

    def __init__(self, employee_id, name):

        super().__init__(
            employee_id,
            name
        )

        self.revenue = 0



    def calculate_salary(self):

        return (
            self.working_hours
            *
            self.base_salary_rate
            +
            self.teaching_slots * 500000
            +
            self.revenue * 0.05
        )



    def update_kpi(self, value):

        self.revenue += value








class Vietcombank:


    def transfer_salary(
        self,
        employee,
        amount
    ):

        print(
            f"VCB chuyển {amount:,.0f} cho {employee.name}"
        )




class Techcombank:


    def transfer_salary(
        self,
        employee,
        amount
    ):

        print(
            f"TCB chuyển {amount:,.0f} cho {employee.name}"
        )




def payment(service, employee, amount):

    service.transfer_salary(
        employee,
        amount
    )






employees = []

current_employee = None




def menu():

    print(
        """
========= HR SYSTEM =========

1. Thêm nhân viên
2. Xem thông tin
3. Cập nhật KPI
4. Tính lương
5. Overloading
6. Thanh toán
7. Xem MRO
8. Thoát

"""
    )





while True:

    menu()

    choice = input(
        "Chọn: "
    )


    if choice == "1":

        print(
            """
1. Lecturer
2. Admission
3. Hybrid
"""
        )

        kind = input(
            "Loại: "
        )


        code = input(
            "Mã nhân viên: "
        )


        if not BaseEmployee.validate_employee_code(code):

            print(
                "Sai mã"
            )

            continue



        name = input(
            "Tên: "
        )



        if kind == "1":

            emp = Lecturer(
                code,
                name
            )


        elif kind == "2":

            emp = AdmissionStaff(
                code,
                name
            )


        else:

            emp = HybridManager(
                code,
                name
            )



        employees.append(emp)

        current_employee = emp



    elif choice == "2":

        if current_employee:

            print(
                current_employee.name
            )

            print(
                current_employee.working_hours
            )



    elif choice == "3":

        if hasattr(
            current_employee,
            "conduct_class"
        ):

            current_employee.conduct_class()



        current_employee.update_kpi(10)




    elif choice == "4":

        print(
            current_employee.calculate_salary()
        )




    elif choice == "5":

        if len(employees) >= 2:

            a = employees[0]
            b = employees[1]

            print(
                a + b
            )

            print(
                a < b
            )




    elif choice == "6":

        service = Vietcombank()

        payment(
            service,
            current_employee,
            current_employee.calculate_salary()
        )




    elif choice == "7":

        print(
            HybridManager.mro()
        )




    elif choice == "8":

        break