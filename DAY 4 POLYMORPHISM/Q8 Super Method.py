class Rbi:
    def homeLoan_ROI(self):
        print("Home loan rate of intrest = 7.5%")
    def carloan(self):
        print("Car loan rate of intrest = 8%")

class Sbi(Rbi):
    def homeLoan_ROI(self):
        print("Home Loan rate of intrest = 6.5%")
        super().homeLoan_ROI()
#BY USING SUPER METHOD YOU CAN ACCESS THE PARENT CLASS METHOD IN CHILD CLASS


obj = Sbi()
obj.homeLoan_ROI()
obj.carloan()