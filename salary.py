class Salary:
    def __init__(self, salary, FoodDin, Entertime, health, personal, WorkBus,):
        self.salary = salary
        self.FoodDin = FoodDin
        self.Entertime = Entertime
        self.health = health
        self.personal = personal
        self.WorkBus = WorkBus

    def total(self):
        # مثال داخل دالة total() في salary.py
        return sum(int(x) for x in [self.FoodDin, self.Entertime, self.health, self.personal, self.WorkBus])


    def finsh(self):
        return(self.salary - self.total())