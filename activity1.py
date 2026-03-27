class A:
    def __init__(self,a):
        self.a = a 

    def __lt__(self,other):
        if self.a < other.a:
            return "obj1 is less than obj2"
        else:
            return "obj1 is more than obj2"
        
    def __eq__(self,other):
        if self.a == other.a:
            return "both are equal"
        else:
            return "not equal"
    

obj1 = A(3)
obj2 = A(5)


obj3 = A(4)
obj4 = A(5)

print(obj1 < obj2)

print(obj3 == obj4)


