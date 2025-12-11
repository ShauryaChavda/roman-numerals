class Roman():
    def __init__(self,a):
        self.a=a
    def convert(self,a):
        if self.a =="1":
            print("The Roman numeral of",a,"is I")
        elif self.a =="2":
            print("The Roman numeral of",a,"is II")
        elif self.a =="3":
            print("The Roman numeral of",a,"is III")
        elif self.a =="4":
            print("The Roman numeral of",a,"is IV")
        elif self.a =="5":
            print("The Roman numeral of",a,"is V")
        elif self.a =="6":
            print("The Roman numeral of",a,"is VI")
        elif self.a =="7":
            print("The Roman numeral of",a,"is VII")
        elif self.a =="8":
            print("The Roman numeral of",a,"is VIII")
        elif self.a =="9":
            print("The Roman numeral of",a,"is IX")
        elif self.a =="10":
            print("The Roman numeral of",a,"is X")
        elif self.a =="11":
            print("The Roman numeral of",a,"is XI")
        elif self.a =="12":
            print("The Roman numeral of",a,"is XII")
        elif self.a =="13":
            print("The Roman numeral of",a,"is XIII")
        elif self.a =="14":
            print("The Roman numeral of",a,"is XIV")
        elif self.a =="15":
            print("The Roman numeral of",a,"is XV")
a=input("What is the number you want to convert to Roman numerals (max 15)?")
b=Roman(a)
b.convert(a)