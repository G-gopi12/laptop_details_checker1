print("LAPTOP DETAILS CHECKER")
class laptop:
    def __init__(self,company,core,ssd,color):
        self.company=company
        self.core=core
        self.ssd=ssd
        self.color=color
    def details(self):
        print(f'{self.company} and {self.core},{self.ssd},{self.color}')
    def true(self):
        if self.company=="DELL":
            print("its good brand")
        elif self.company=="HP":
            print("its also average")
        elif self.company=="lenovo":
            print("its worst")
    def false(self):
        if self.core=='i3':
            print("dont take this")
            print('please take i5 or i7')
        if self.core=='i5' and 'i7':
            print("good selection")
    def no(self):
        if self.color=='silver':
            print('its good')
        elif self.color=="black":
            print("why did you take black color")
            print("always prefer silver")
    def ans(self):
        if self.ssd==512:
            print('take 1tb ssd for storage purpose')
            print("prefer 1tb because future plan")
        elif self.ssd=='1tb':
            print("nice good selection")
gopi=laptop("lenovo",'i7',512,'silver')
gopi.details()
gopi.true()
gopi.false()
gopi.no()
gopi.ans()

