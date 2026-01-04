#lambda function

square = lambda x:x*x
print(square(5))

#scope
x=10
def demo():
    x=5
    print(x)
demo()
print(x)

#oop
#class and object
#class a blueprint for creating objects
class user:
    pass
u1=user()

class user:
    def __init__(self,name):
     self.name= name
    def display(self):
       print(self.name)
u1=user("Koushal")
u1.display()

#car class example
class car:
    def __init__(self,brand,model,year):
        self.brand=brand
        self.model=model
        self.year=year
    def display(self):
        print(f"{self.brand} {self.model} ({self.year})")
    def age(self,current_year):
        return current_year-self.year
    
#object
car1 =car("toyota","corolla", 2018)
car2 =car("honda","civic", 2020)
car1.display()
car2.display()
current_year=2025
print(f"car1 age:{car1.age(current_year)}")
print(f"car2 age:{car2.age(current_year)}")

#book class with __str__ and __repr__
class book:
    def __init__(self,title,author):
     self.title=title
     self.author=author
    def __str__(self):
        return f"book: {self.title} by {self.author}"
    def __repr__(self):
        return f"book(title='{self.title}', author='{self.author}')"

book1=book("1984","George Orwell")
print(book1)
print(repr(book1))