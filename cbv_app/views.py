from django.shortcuts import render

# CBV Step 1: import the TemplateView class 
from django.views.generic import TemplateView 

# import login_required - for a function based view 
from django.contrib.auth.decorators import login_required 
# import LoginRequiredMixin - for a class based view 
from django.contrib.auth.mixins import LoginRequiredMixin 
# import cache_control , never_cache
from django.views.decorators.cache import cache_control , never_cache

############### ListView Demo ###############
# ListView Step 0: import the Model class 
from cbv_app.models import School
# ListView Step 1: import the ListView class 
from django.views.generic import ListView
# import method_decorator & never_cache
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache

# ListView Step 2: define a View Class and inherit it from the ListView class:
# inherit the class based view with LoginRequiredMixin also
# apply method_decorator
@method_decorator(never_cache , name='dispatch')
class SchoolListView (LoginRequiredMixin , ListView): 
    # ListView Step 3: associate the ViewClass with the Template file:
    template_name = 'cbv_app/school_list.html' 
    # initialize the login_url property with the target url of teh view to 
    # open if the unauthorized access is taking place. 
    login_url = 'signin'
    # ListView Step 4: associate the ViewClass with the model 
    # model = ModelClassName 
    model = School
    # ListView Step 5: set the name of the list that would be accessed in the HTML file. 
    # context_object_name = ‘list_name’
    context_object_name = 'school_list'
    
    # define spel. member function
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Retrieve data from session in the target pages 
        ret_username = self.request.session.get('ses_uname') 
        print("session data: ",ret_username)
        return context

############## DetailView Demo #################
# ListView Step 0: import the Model class 
from cbv_app.models import School
# DetailView Step 1: import the DetailView class 
from django.views.generic import DetailView

# DetailView Step 2: create a View class and extend / inherit it from the DetailView class
# inherit the class based view with LoginRequiredMixin also 
class SchoolDetailView (LoginRequiredMixin , DetailView): 
    # DetailView Step 3: associate the ViewClass with the Template file: 
    template_name = 'cbv_app/school_detail.html'
    # initialize the login_url property with the target url of teh view to 
    # open if the unauthorized access is taking place. 
    login_url = 'signin'
    # DetailView Step 4: associate the ViewClass with the model 
    # model = ModelClassName 
    model = School
    # DetailView Step 5: set the name of the list that would be accessed in the HTML file. 
    # context_object_name = ‘list_name’ 
    context_object_name = 'school_item_list'

################## CreateView Demo ##################
# CreateView Step 1: import CreateView 
from django.views.generic.edit import CreateView

# import model
from cbv_app.models import School

# CreateView Step 2: define a Class Based View for insertion and extend / 
# inherit it from the CreateView:
# inherit the class based view with LoginRequiredMixin also
class SchoolCreateView (LoginRequiredMixin , CreateView):
    # CreateView Step 3: associate the ViewClass with the Template file: 
    # template_name = ‘AppFolder/TemplateFile.html’ 
    template_name = 'cbv_app/school_create.html'
    # initialize the login_url property with the target url of teh view to 
    # open if the unauthorized access is taking place. 
    login_url = 'signin'
    # CreateView Step 4: associate the ViewClass with the model 
    # model = ModelClassName
    model = School
    # CreateView Step 5: choose the fields from the model to be present in the model 
    # fields = (‘column_name’ , ‘column_name’ , ‘column_name’) 
    fields = ('name','principal','location')
    
############## DeleteView Demo ######################
# DeleteView Step 1: import DeleteView & reverse_lazy 
from django.views.generic.edit import DeleteView 
from django.urls import reverse_lazy
# import model
from cbv_app.models import School

# DeleteView Step 2: define a class based view to perform deletion \
# & inherit this class from the DeleteView class: 
# inherit the class based view with LoginRequiredMixin also
class SchoolDeleteView (LoginRequiredMixin , DeleteView):
    # DeleteView Step 3: associate the ViewClass with the model 
    # model = ModelClassName
    model = School
    # initialize the login_url property with the target url of teh view to 
    # open if the unauthorized access is taking place. 
    login_url = 'signin'
    # DeleteView Step 4: setup the success URL 
    # the user will be sent to this page after the record has been deleted. 
    # success_url = reverse_lazy(‘target_url’)
    success_url = reverse_lazy('school_list')
    

################# UpdateView Demo #################
# function based view for success_url for updation
# apply the decorator login_recuired
# apply cache decorator 
@login_required(login_url='signin') 
@cache_control(no_cache=True , must_revalidate=True, no_store=True)
def school_updation_success(request): 
    # associate the view with its template 
    return render(request, "cbv_app/school_updation_success.html")

# Step 1: import UpdateView 
from django.views.generic.edit import UpdateView
# import reverse_lazy
from django.urls import reverse_lazy
# import model
from cbv_app.models import School

# Step 2: define a class based view for updation and inherit it from the UpdateView:
# inherit the class based view with LoginRequiredMixin also
class SchoolUpdateView (LoginRequiredMixin , UpdateView):
    # Step 3: set the model 
    # model = ModelName
    model = School
    # initialize the login_url property with the target url of teh view to 
    # open if the unauthorized access is taking place. 
    login_url = 'signin'
    # Step 4: choose which model fields to display in the updation form 
    # fields = (‘model_field_name’ , ‘model_field_name’) 
    fields = ('name' , 'principal' , 'location')
    # Step 5: Specify the success_url (the url to redirect to after successful updation) 
    # success_url = reverse_lazy(‘url_name’) 
    success_url = reverse_lazy('school_updation_success')
    
####################################################

# signup
# import the built in User forms
from cbv_app.forms import UserForm, UserProfileInfoForm

def view_signup(request):
    # check if the user is already logged in using "is_authenticated" property of user 
    if request.user.is_authenticated: 
        # user is already logged in 
        # redirect the user to the school_list page 
        return redirect('school_list') 
    
    # define empty dictionary
    data = {}
    
    # check if the form is submitted or not 
    if request.method == 'POST': 
        # form is submitted
        # get the form object with the User data
        # create object of UserForm 
        userform = UserForm(data=request.POST)
        # create object of UserProfileInfoForm
        userprofileinfoform = UserProfileInfoForm(data=request.POST)
        # check if the form is valid
        if userform.is_valid() and userprofileinfoform.is_valid():
            # both the forms are valid
            # save the user_form data to the model
            user = userform.save()
            # hash the password field 
            user.set_password(user.password)
            # save the user_form data to the model again
            user = userform.save()
            # save the profile_form data to the model
            profile = userprofileinfoform.save()
            # set the profile's user object 
            profile.user = user 
            # save the profile data again 
            profile.save()
            # load success message in the dictionary
            data['msgsuccess'] = "Signup complete!"
        else:
            # forms are invalid
            # load error message in the dictionary
            data['msgerror'] = "Error is signup!"
            print(userform.errors)
            print(userprofileinfoform.errors)
    else:
        # form not submitted
        # for the 1st time load, create an empty form 
        # create object of UserForm 
        userform = UserForm()
        # create object of UserProfileInfoForm
        userprofileinfoform = UserProfileInfoForm()
        
    # load the forms in the dictionary
    data['userform'] = userform
    data['userprofileinfoform'] = userprofileinfoform
    # associate the view with its template & send thd data
    return render(request, "cbv_app/signup.html", context=data)

####################################################
# for signin, import authenticate & login
from django.contrib.auth import authenticate
from django.contrib.auth import login as auth_login
from django.shortcuts import redirect

# signin
def view_signin(request):
    # check if the user is already logged in using "is_authenticated" property of user 
    if request.user.is_authenticated: 
        # user is already logged in 
        # redirect the user to the school_list page 
        return redirect('school_list') 
    
    # Initialize empty dictionary to store cookie data 
    mydata = {'cookie_key_uname': '', 'cookie_key_pass': ''}
    # Check if cookies exist and pre-fill the form
    if request.COOKIES.get('cookie_key_uname'):
        # cookies exist 
        # retrieve cookie values & insert in dictionary
        mydata['cookie_key_uname'] = request.COOKIES.get('cookie_key_uname' , '')
        mydata['cookie_key_pass'] = request.COOKIES.get('cookie_key_pass' , '')
    
    # check if the form has been submitted or not 
    if request.method == 'POST':
        # form submitted
        # get the data from the form 
        uname = request.POST.get('fusername') 
        passw = request.POST.get('fpassword')
        # authenticate the user using a built in function - authenticate()
        user = authenticate(request, username=uname, password=passw)
        # check is the user credentials are correct or not
        if user:
            # user is authenticated
            # create the session and store user data in it. 
            request.session['ses_uname'] = uname 
            # login the user
            auth_login(request , user)
            # prepare an HttpResponse object - with the page to be redirected to 
            responseobj = redirect('school_list') 
            # check if the Checkbox is checked or not 
            if request.POST.get('chk', 'NA') == 'RememberMe': 
                # checkbox is checked 
                # create the cookie - store data in cookie 
                responseobj.set_cookie('cookie_key_uname', uname, max_age=60 * 60 * 24 * 7)  # 1 week 
                responseobj.set_cookie('cookie_key_pass', passw, max_age=60 * 60 * 24 * 7)  # 1 week
            else:
                # checkbox is not checked
                # remove the cookies when the "Remember Me" checkbox is not checked.
                responseobj.delete_cookie('cookie_key_uname') 
                responseobj.delete_cookie('cookie_key_pass')
            # save the cookie file on the client device & redirect
            return responseobj 
        else:
            # user is not authenticated
            # store message in dictionary
            mydata['msg'] = "user is not authenticated"
            return render(request, "cbv_app/signin.html",context=mydata)
    else:
        # form not submitted
        # associate the view with its template 
        return render(request, "cbv_app/signin.html",context=mydata)
    
##########################################################

# for logout, import logout 
from django.contrib.auth import logout as auth_logout

# logout
# apply the decorator login_recuired
@login_required(login_url='signin') 
@cache_control(no_cache=True , must_revalidate=True, no_store=True)
def view_signout(request):
    # delete all the data stored in session
    del request.session['ses_uname'] 
    request.session.flush()  
    # destroy session - call the built-in logout() 
    auth_logout(request) 
    # redirect the user to home page (signin) 
    return redirect('signin') 

# view for image upload
# import model
from cbv_app.models import PictureModel
# import form
from cbv_app.forms import PictureForm

def view_image_upload(request):
    # empty dictionary
    d = {}
    # check if the form was submitted 
    if request.method == 'POST': 
        # form submitted
        # get the form data along with the file 
        form = PictureForm(request.POST, request.FILES)
        # check if the form is valid 
        if form.is_valid(): 
            # save the form along with the file content 
            form.save() 
            # load success message in dictionary
            d['successmsg'] = 'Image uploaded successfully!'
    else:
        # form not submitted
        # form object
        form = PictureForm()
    # add in dictionary
    d['form'] = form
    # render
    return render(request , 'cbv_app/image_upload.html', context=d)

# import model
from cbv_app.models import PictureModel

# view for downloads
def view_image_download(request):
    # retrieve all the records in the Picture model
    all_pictures = PictureModel.objects.all()
    # add in dictionary
    d = {'all_pictures':all_pictures}
    # render the template and send the dictionary
    return render(request , 'cbv_app/image_download.html' , context=d)

############### fetch API ###########
# import requests 
import requests

# create a view to fetch data from API 
def view_fetch_api(request):
    # fetch the data from the API and decode the data in JSON form 
    # response_object = requests.get('url').json() 
    response = requests.get('https://dummyjson.com/comments').json()
    # print(response)
    # print(response['comments'])
    # print(response['comments'][0])
    # print("Comment: " , response['comments'][0]['body'])
    # print("Number of likes: " , response['comments'][0]['likes'])
    # print("Posted By User (full name): " , response['comments'][0]['user']['fullName'])
    # traverse the list
    # for i in range(0, len(response['comments'])):
    #     print("Comment: " , response['comments'][i]['body'])
    #     print("Number of likes: " , response['comments'][i]['likes'])
    #     print("Posted By User (full name): " , response['comments'][i]['user']['fullName'])
    #     print("**************************************")
    # render the template and send the dictionary
    return render(request , 'cbv_app/fetch_api.html', {'comments' : response['comments']})


# Create a View to return the JSON data from Model:
# imports 
from django.http import JsonResponse 
from rest_framework.decorators import api_view 
from rest_framework.response import Response 
# import model 
from cbv_app.models import School 
# import Custom serializer 
from cbv_app.serializers import SchoolSerializer 

# define the view
# apply the api_view decorator and set it to GET mode 
@api_view(['GET'])
def share_school_api(request):
    # get all the records from the model 
    records = School.objects.all()
    # convert records fetched from Model to JSON 
    serializer_object = SchoolSerializer(records , many=True)
    # return the JSON response 
    return Response(serializer_object.data) 
    

# Create a view to pass data to api and it returns JSON data from Model 
# imports 
from rest_framework.decorators import api_view 
from rest_framework.response import Response 
# import model 
from cbv_app.models import School 
# import Custom serializer 
from cbv_app.serializers import SchoolSerializer 
 
# apply the api_view decorator and set it to GET mode 
@api_view(['GET']) 
# define the view
def share_schools_by_location(request, loc): 
    # fetch the schools where the loc matches 
    # schools = School.objects.filter(location=loc)                 # case sensitive search 
    # or 
    schools = School.objects.filter(location__iexact=loc)           # case insensitive search
    print(schools) 
    # check if records have come 
    if schools: 
        # schools found 
        # convert records fetched from Model to JSON 
        serializer = SchoolSerializer(schools , many=True) 
        # return the JSON response 
        return Response(serializer.data, status=200) 
    else: 
        # schools not found 
        # send error message as JSON response 
        return Response({'error':'No School Found'}, status=404) 
    

# define a view to insert data to model using API
# import status
from rest_framework import status
# imports 
from rest_framework.decorators import api_view 
from rest_framework.response import Response 
# import model 
from cbv_app.models import School 
# import Custom serializer 
from cbv_app.serializers import SchoolSerializer

# apply the api_view decorator and set it to GET, POST mode 
@api_view(['GET','POST'])
# define the view
def add_new_school(request):
    # fetch the data from the querystring 
    # variable = request.GET.get('querystring_parameter') 
    # Here, name, principal and location are called querystring parameters.
    name = request.GET.get('name')
    principal = request.GET.get('principal') 
    location = request.GET.get('location')
    
    # check if all the values are provided 
    if not all([name, principal, location]):
        # not all querystring_parameters are provided 
        # return an error message as response 
        return Response( 
            {
                "error":"Missing one or more requires fields -> name, principal, location"
            }, 
            status.HTTP_400_BAD_REQUEST 
        ) 
    
    # create a JSON key-value variable with user data 
    data = { 
        'name':name, 
        'principal':principal, 
        'location':location 
    }
    
    # convert records fetched from JSON using serializer 
    serializer = SchoolSerializer(data=data) 
    
    # check the validity of data 
    if serializer.is_valid(): 
        # data is valid 
        # save the data in the model 
        serializer.save() 
        # return the data saved as response 
        return Response( 
            serializer.data, 
            status.HTTP_201_CREATED 
        ) 
    else:
        # data is invalid
        # return an error message as response 
        return Response( 
            serializer.errors, 
            status.HTTP_400_BAD_REQUEST 
        ) 