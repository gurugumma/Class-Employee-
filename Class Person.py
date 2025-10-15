from datetime import date
class Person:

    def __init__(self,name,country,date_of_birth):
        self.name = name
        self.country = country
        self.date_of_birth = date_of_birth

    def calculate_age(self):
       today = date.today()
       age = today.year - self.date_of_birth.year
       if today<date(today.year,self.date_of_birth.month,self.date_of_birth.day):
          age-=1
          return age
 #Example usage

Person = Person("Anji.Markapuram".date(2007,6,5))


print("calculate age for each person")
print("***********************************")
print("Person1:")
print("Anji",Person1.name)
print("Markapuram",Person1.country)
print("2007-6-5",Person.date_of_birth)
print("18",Person1.calculate_age())      
