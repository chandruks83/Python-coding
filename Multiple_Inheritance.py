class A:
    def a(self):
        pass

class B:
    def b(self):
        pass

class C(A, B):
    def c(self):
        pass

    def b(self): #Method overriding
        pass
