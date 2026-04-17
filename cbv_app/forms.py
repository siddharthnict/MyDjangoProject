# import forms
from django import forms
# import the User class 
from django.contrib.auth.models import User 
# import the model
from cbv_app.models import UserProfileInfo

# define a class that represents the SignUp for User built model
class UserForm(forms.ModelForm):
    # hide the password 
    password = forms.CharField(widget=forms.PasswordInput()) 
    # define inner class Meta
    class Meta:
         # set the model
         model = User
         # set the fields to display in the form
         fields = ('username','password','email','first_name','last_name')
         

# define a class that represents the SignUp for UserProfileInfo built model
class UserProfileInfoForm(forms.ModelForm):
    # define inner class Meta
    class Meta:
        # set the model
        model = UserProfileInfo
        # set the fields to display in the form
        fields = ('phone',)

# form for Image Upload

# import model
from cbv_app.models import PictureModel

# Create a form to upload the image along with some text 
class PictureForm (forms.ModelForm): 
    # define inner class - Meta 
    class Meta: 
        # specify the model 
        model = PictureModel 
        # specify the fields 
        fields = ('name' , 'img') 