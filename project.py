import webbrowser

# ------------------ Person Class ------------------
class Person:
    def __init__(self, name, money, mood, healthRate):
        self.name = name
        self.money = money
        self.mood = mood
        self.healthRate = max(0, min(healthRate, 100))

    def sleep(self, hours):
        if hours == 7:
            self.mood = "Happy"
        elif hours < 7:
            self.mood = "Tired"
        else:
            self.mood = "Lazy"

    def eat(self, meals):
        if meals == 3:
            self.healthRate = 100
        elif meals == 2:
            self.healthRate = 75
        elif meals == 1:
            self.healthRate = 50

    def buy(self, items):
        self.money -= items * 10


# ------------------ Car Class ------------------
class Car:
    def __init__(self, name, fuelRate, velocity=0):
        self.name = name
        self.fuelRate = max(0, min(fuelRate, 100))
        self.velocity = max(0, min(velocity, 200))

    def run(self, velocity, distance):
        self.velocity = max(0, min(velocity, 200))

        fuel_needed = (distance / 10) * 10  # 10% per 10km

        if self.fuelRate >= fuel_needed:
            self.fuelRate -= fuel_needed
            self.stop(0)
        else:
            max_distance = (self.fuelRate / 10) * 10
            self.fuelRate = 0
            remain = distance - max_distance
            self.stop(remain)

    def stop(self, remain_distance):
        self.velocity = 0

        if remain_distance > 0:
            print(f"Car stopped. Remaining distance: {remain_distance} km")
        else:
            print("You arrived at destination.")


# ------------------ Employee Class ------------------
class Employee(Person):
    def __init__(self, name, money, mood, healthRate,
                 emp_id, car, email, salary, distanceToWork):

        super().__init__(name, money, mood, healthRate)

        self.id = emp_id
        self.car = car
        self.email = email
        self.salary = salary
        self.distanceToWork = distanceToWork

    def work(self, hours):
        if hours == 8:
            self.mood = "Happy"
        elif hours > 8:
            self.mood = "Tired"
        else:
            self.mood = "Lazy"

    def drive(self):
        self.car.run(self.car.velocity, self.distanceToWork)

    def refuel(self, gasAmount=100):
        self.car.fuelRate = min(100, self.car.fuelRate + gasAmount)

    def send_mail(self, to, subject, body):
        print(f"Sending mail to {to}")
        print("Subject:", subject)
        print("Body:", body)


# ------------------ Office Class ------------------
class Office:

    employeesNum = 0

    def __init__(self, name):
        self.name = name
        self.employees = []

    def get_all_employees(self):
        return self.employees

    def get_employee(self, empId):
        for emp in self.employees:
            if emp.id == empId:
                return emp
        return None

    def hire(self, employee):
        self.employees.append(employee)
        Office.employeesNum += 1

    def fire(self, empId):
        emp = self.get_employee(empId)
        if emp:
            self.employees.remove(emp)
            Office.employeesNum -= 1

    def deduct(self, empId, deduction):
        emp = self.get_employee(empId)
        if emp:
            emp.salary -= deduction

    def reward(self, empId, reward):
        emp = self.get_employee(empId)
        if emp:
            emp.salary += reward

    def check_lateness(self, empId, moveHour):
        emp = self.get_employee(empId)

        if emp:
            late = Office.calculate_lateness(
                9, moveHour, emp.distanceToWork, emp.car.velocity
            )

            if late:
                self.deduct(empId, 10)
                print("Late: Salary deducted -10")
            else:
                self.reward(empId, 10)
                print("On time: Salary rewarded +10")

    @staticmethod
    def calculate_lateness(targetHour, moveHour, distance, velocity):

        if velocity == 0:
            return True

        time = distance / velocity
        arrival = moveHour + time

        return arrival > targetHour

    @classmethod
    def change_emps_num(cls, num):
        cls.employeesNum = num


# ------------------ Random Website Program ------------------
import random

def open_random_website():
    websites = [
        "https://www.google.com",
        "https://www.facebook.com",
        "https://www.github.com",
        "https://www.youtube.com",
        "https://www.stackoverflow.com"
    ]

    site = random.choice(websites)
    webbrowser.open(site)
    print("Opened:", site)


# ------------------ Testing ------------------
if __name__ == "__main__":

    # Open random website
    open_random_website()

    # Create Car
    car1 = Car("Fiat128", 80, 100)

    # Create Employee
    samy = Employee(
        "Samy", 1000, "Happy", 90,
        1, car1, "samy@iti.com", 5000, 20
    )

    # Create Office
    iti = Office("ITI Smart Village")

    # Hire Samy
    iti.hire(samy)

    # Test actions
    samy.sleep(7)
    samy.eat(3)
    samy.buy(2)

    samy.work(8)
    samy.refuel()

    samy.drive()

    iti.check_lateness(1, 8)  # left at 8 AM

    print("Salary:", samy.salary)
    print("Mood:", samy.mood)
    print("Health:", samy.healthRate)
