# load the settings file of the project 
# whenever a standalone python script is manking changes to the DJANGO module,  
# we need to import the settings.py file 
import os 
os.environ.setdefault('DJANGO_SETTINGS_MODULE','MyDjangoProject.settings') 
 
# run the django.setup() to load your settings 
import django 
django.setup() 

##################################3
# import Faker 
from faker import Faker 
# import model
from mydjangoapp.models import Customer

# declare object of Faker class 
fake = Faker() 

# loop
for i in range(100):
    ########### generate fake data ##########
    # generate fake data from Faker - fake.name()
    fknm = fake.name()
    # generate fake data from Faker - fake.phone_number()
    fkph = fake.phone_number()
    # generate fake data from Faker - fake.ascii_free_email()
    fkeml = fake.ascii_free_email()
    ########## save fake data in model ###########
    # declare Model class object with data
    fkcust = Customer(name=fknm, phone=fkph, email=fkeml)
    # save the new record in the model
    fkcust.save()

print("100 fake customers inserted in the Customer model...")