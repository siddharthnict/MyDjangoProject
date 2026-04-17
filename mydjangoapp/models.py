from django.db import models

# Create your models here.
# define a class, name of which will be the name of the table
# inherit this class from the built in Model class
class User (models.Model):
    # declare the columns of this model / 
    # table as attributes / data members of this class
    # column_name = models.CharField(max_length=n)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    fullname = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    # define spl. member function
    def __str__(self):
        return str(self.id) + ". " + self.username

class Customer(models.Model):
    name = models.CharField(max_length=50)
    phone = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    date_created = models.DateTimeField(auto_now_add=True , null=True)
    # define spl. member function
    def __str__(self):
        return str(self.id) + " | " + self.name + " | " + str(self.date_created)
    
class Tag(models.Model):
    name = models.CharField(max_length=50)
    # define spl. member function
    def __str__(self):
        return str(self.id) + " | " + self.name

class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.FloatField()
    # define a many-to-many field
    producttag = models.ManyToManyField(Tag)
    # define spl. member function
    def __str__(self):
        return str(self.id) + " | " + self.name
    
class Order(models.Model):
    # attribute_name = models.ForeignKey(OtherModelName, null=False/True, on_delete=models.SET_NULL) 
    cust = models.ForeignKey(Customer , null=True , on_delete=models.SET_NULL)
    prod = models.ForeignKey(Product , null=True, on_delete=models.SET_NULL)
    # define spl. member function
    def __str__(self):
        return str(self.id)