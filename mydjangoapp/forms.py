# import forms 
from django import forms

# for select - input_target_currency
currencies = [ 
    ('Value' , 'Select Currency'), 
    ('USD','US Dollar'), 
    ('SGD','Singapore Dollar'), 
    ('AED','Abu Emirates Dhirams'),
]

# define a class to create a new form for Customer insertion 
# this class needs to be inherited from the built in class - forms.Form
class CurrencyConvertorForm(forms.Form):
    # create the form fields 
    # these fields would be the data members of this class
    input_amount_inr = forms.FloatField()
    input_target_currency = forms.CharField(widget=forms.Select(choices=currencies))
    
class CustomerInsertionForm(forms.Form):
    # create the form fields
    input_name = forms.CharField()
    input_phone = forms.CharField()
    input_email = forms.EmailField()

##################### Model Form ##############
# import the Customer model
from mydjangoapp.models import Customer

# define a class for the Model form 
# inherit this class from the built in ModelForm class
class CustomerModelForm (forms.ModelForm):
    # create an inline class - Meta
    class Meta:
        # specify the model to be used in this form 
        # model = ModelClassName
        model = Customer
        # specify the fields to be used in the form from the model 
        # fields = ['field_name1', 'field_name2', 'field_name3']
        fields = ['name','phone','email']

    