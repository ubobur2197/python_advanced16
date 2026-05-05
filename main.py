class DynObject:
    def __init__(self):
        self.attrs = {}

    def add_attr(self, name, value):
        self.attrs[name] = value
        setattr(self, name, value)

    def remove_attr(self, name):
        if name in self.attrs:
            del self.attrs[name]
            delattr(self, name)

    def get_attr(self, name):
        return self.attrs.get(name)

    def update_attr(self, name, value):
        if name in self.attrs:
            self.attrs[name] = value
            setattr(self, name, value)
        else:
            self.add_attr(name, value)

    def list_attrs(self):
        return list(self.attrs.keys())

class Person(DynObject):
    def __init__(self, name, age):
        super().__init__()
        self.add_attr('name', name)
        self.add_attr('age', age)

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

p = Person('John Doe', 30)
print(p.name)
print(p.age)
p.greet()
p.add_attr('city', 'New York')
print(p.city)
p.remove_attr('city')
try:
    print(p.city)
except AttributeError:
    print("Attribute 'city' does not exist")
p.update_attr('age', 31)
print(p.age)
print(p.list_attrs()) 
class Car(DynObject):
    def __init__(self, brand, model):
        super().__init__()
        self.add_attr('brand', brand)
        self.add_attr('model', model)

    def describe(self):
        print(f"This is a {self.brand} {self.model}.")

c = Car('Toyota', 'Corolla')
print(c.brand)
print(c.model)
c.describe()
c.add_attr('year', 2015)
print(c.year)
c.remove_attr('year')
try:
    print(c.year)
except AttributeError:
    print("Attribute 'year' does not exist")
c.update_attr('model', 'Camry')
print(c.model)
print(c.list_attrs())