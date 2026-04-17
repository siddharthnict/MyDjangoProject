from django.db import models
# import reverse 
from django.urls import reverse 

# define a class that represents the School's model 
class School(models.Model): 
    # declare all the columns 
    name = models.CharField(max_length=255) 
    principal = models.CharField(max_length=255) 
    location = models.CharField(max_length=255) 
    # define the __str__() 
    def __str__(self): 
        return self.name
    # define spl. get_absolute_url() 
    def get_absolute_url(self):
        # here, we need to define which url will be opened once the submit
        # has been clicked
        return reverse("school_list")

# import the User class 
from django.contrib.auth.models import User 

# create a model that represents your User 
# inherit this class from the built in models.Model
class UserProfileInfo (models.Model):
    # declare a foreign key object of the User 
    user = models.ForeignKey(User , null=True, on_delete=models.SET_NULL) 
    # define additional features 
    phone = models.CharField(max_length=255)
    # define the __str__()
    def __str__(self):
        return self.user.username

############### model for image file upload ##############
class PictureModel (models.Model):
    name = models.CharField(max_length=255)
    img = models.ImageField(upload_to="userimages/")