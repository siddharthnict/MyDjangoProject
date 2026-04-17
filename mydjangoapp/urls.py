from django.urls import path
# import all the views from the views.py file here 
# from application_name import views
from mydjangoapp import views


# define urlpattern list 
urlpatterns = [ 
    # set the path 
    # path('url', views.functionname),
    path('simple' , views.view_simple),
    path('view2' , views.view_2),
    path('fetchcust' , views.view_fetch_customers),
    path('djangoform1',views.view_django_form_1),
    path('djangoform2',views.view_django_form_2),
    path('modelform1' , views.view_model_form_1),
    path('cbv1' , views.view_class_based_1.as_view()),
    path('cbv2' , views.view_class_based_2.as_view()),
]