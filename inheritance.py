class Parent:
    def parent_method(self, name):
        self.name = name
        print(f"name is {name}")


class Child(Parent):
    def child_method(self, name):
        super().parent_method(name)


class InitClass():
    def __init__(self, init_var):
        self.init_var = init_var
        print(f'Initializer var is {self.init_var}')

        
##p = Parent()
##p.parent_method('chandru')
##c = Child()
##c.child_method('vedu')


iclass = InitClass(10)
