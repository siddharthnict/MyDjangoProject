from django.shortcuts import render
# import HttpResponse: this represents the server's response
from django.http import HttpResponse

# Create your views here.
# define a function that will be executed by the client's request 
# every view function will have an argument - request 
# every view function will need to return something via HttpResponse
def view_simple(request):
    return HttpResponse('<h1>Welcome to Django</h1><p>Hello World</p>')

def view_2(request):
    # Passing data from the View to the Template
    # create a dictionary with key-value pairs of data that you want to pass
    d={}
    d['key_data1'] = "Jaiveer Vardhan Arora"
    d['key_data2'] = 'jaiveer@gmail.com'
    # connect the view and the template 
    # render the template and pass the dictionary
    # open the template file from this view 
    # return render(request , 'django_app_name/templatename.html', context=dictionary_name)
    return render(request, 'mydjangoapp/view_2_template.html', context=d)

# fetch the model
from mydjangoapp.models import Customer

def view_fetch_customers(request):
    # create a list of User model records 
    # listname = ModelClassName.objects.all()
    allcustlist = Customer.objects.all()
    # create an empty dictionary  
    mydata = {} 
    # add the list to the dictionary
    mydata['allcustlist'] = allcustlist
    # render the template & send the data via context
    return render(request, 'mydjangoapp/template_fetch_customers.html', context=mydata)

# import the form
from mydjangoapp.forms import CurrencyConvertorForm

def view_django_form_1(request):
    # create empty dictionary
    mydata = {}
    # check if the page is loaded due to submit button click
    if request.method == 'POST':
        # this view function is called due to reload and submit button click
        # declare object of the form class - CurrencyConvertorForm along with its data 
        form1 = CurrencyConvertorForm(request.POST)
        # check if the form is valid - free from any validation errors
        if form1.is_valid():
            # form is valid 
            # capture the form data 
            # variable = form_object.cleaned_data.get('form_field_name')
            amtinr = form1.cleaned_data.get('input_amount_inr')
            targetcur = form1.cleaned_data.get('input_target_currency')
            # perform processing on form data
            if targetcur=='USD':
                targetamt = amtinr * 0.011
            elif targetcur=='SGD':
                targetamt = amtinr * 0.014
            elif targetcur=='AED':
                targetamt = amtinr * 0.040
            else:
                targetamt = 0.0
            # add the variables to the dictionary
            mydata['targetamt'] = targetamt
            mydata['amtinr'] = amtinr
            mydata['targetcur'] = targetcur
        else:
            # form is invalid 
            print('form is invalid') 
    else:
        # page is loaded for the 1st time
        # declare object of the Form class 
        form1 = CurrencyConvertorForm()

    # store the empty form in dictionary
    mydata['form1']=form1
    # render the template & send the data via context
    return render(request, 'mydjangoapp/template_django_form_1.html', context=mydata)

# import the form
from mydjangoapp.forms import CustomerInsertionForm
# import the model
from mydjangoapp.models import Customer

def view_django_form_2(request):
    # create empty dictionary
    mydata = {}

    # check if the page is loaded due to submit button click
    if request.method == 'POST':
        # this view function is called due to reload and submit button click
        # declare object of the form class - CustomerInsertionForm along with its data 
        form1 = CustomerInsertionForm(request.POST)
        # check if the form is valid - free from any validation errors
        if form1.is_valid():
            # form is valid 
            # capture the form data 
            # variable = form_object.cleaned_data.get('form_field_name')
            nm = form1.cleaned_data.get('input_name')
            ph = form1.cleaned_data.get('input_phone')
            em = form1.cleaned_data.get('input_email')
            ######### insert form data in the model ##############
            # declare Model class object: 
            # model_object = ModelClassName(field1=value1, field2=value)
            custobj = Customer(name=nm, phone=ph, email=em)
            #  save the new record in the model: 
            # model_object.save()
            custobj.save()
            ######################################################
            # add the variables to the dictionary
            mydata["successmsg"] = 'Customer record inserted!'
        else:
            # form is invalid 
            # add the variables to the dictionary
            mydata['errormsg'] = 'form is invalid!'
    else:
        # page is loaded for the 1st time
        # declare object of the Form class 
        form1 = CustomerInsertionForm()
    # store the empty form in dictionary
    mydata['form1']=form1
    # render the template & send the data via context
    return render(request, 'mydjangoapp/template_django_form_2.html', context=mydata)

# import the model form from the forms.py file 
from mydjangoapp.forms import CustomerModelForm

def view_model_form_1(request):
    # create empty dictionary
    mydata = {}

    # Step 1: Check if the submit button has been clicked 
    # Check if the request method is POST 
    if request.method == 'POST': 
        # the user has clicked on the submit button
        # Step 2: get the form with data 
        # declare a new form object which includes the user input
        form1 = CustomerModelForm(request.POST)
        # Step 3: check if the form data is valid 
        if form1.is_valid() == True: 
            # form is valid 
            # Step 4: save the form data in the model 
            form1.save(commit = True) 
            # add message to dictionary
            mydata['successrmsg'] = 'Customer Added!'
        else:
            # form is invalid
            # add message to dictionary
            mydata['errormsg'] = 'Form is Invalid!'
    else:
        # the user has not clicked on the submit button 
        # page loaded for the 1st time
        # declare object of the Form class
        form1 = CustomerModelForm()

    # add form in dictionary
    mydata['form1'] = form1
    # render the template & send the data via context
    return render(request, 'mydjangoapp/template_model_form_1.html', context=mydata)

##########################################

# class based views
# CBV Step 1: import the View class 
from django.views.generic import View

# CBV Step 2: define a class that represents the view 
# CBV Step 3: inherit this class from the built in View class 
class view_class_based_1 (View):
    # CBV Step 4: to display some message via the response – define a member function – get() 
    def get(self, request):
        # CBV Step 5: display some message via response 
        return HttpResponse("<h1>Welcome to Class based View</h1>") 
############################################

# CBV Step 1: import the TemplateView class 
from django.views.generic import TemplateView

# CBV Step 2: define a class that represents the view 
# CBV Step 3: inherit this class from the built in TemplateView class
class view_class_based_2 (TemplateView):
    # CBV Step 4: associate the template file with the view – use the template_name property 
    # template_name = ‘template_folder/template_file’
    template_name = "mydjangoapp/template_class_based_view_2.html"
    # CBV Step 5: define a member function of the TemplateView class – get_context_data() 
    def get_context_data(self, **kwargs):
        # call the super class’s get_context_data() 
        # this function returns a dictionary which we need to populate and send to the template 
        # context = super().get_context_data(**kwargs)
        context = super().get_context_data(**kwargs)
        # populate the context dictionary with data 
        # context[‘key’] = value
        context['key_data1'] = "Jaiveer Vardhan Arora"
        context['key_data2'] = 'jaiveer@gmail.com'
        # return the context dictionary
        return context
############################################