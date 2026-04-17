from django.urls import path
# import all the views from the views.py file here 
# from application_name import views
from cbv_app import views
# import settings 
from django.conf import settings 
# import static 
from django.conf.urls.static import static 

# define urlpattern list 
urlpatterns = [ 
    # set the path 
    # path('url', views.functionname),
    path('school_list' , views.SchoolListView.as_view(), name='school_list'),
    path('school_create' , views.SchoolCreateView.as_view(), name='school_create'),
    # path(‘<int:pk>’,views.ViewClassName.as_view(), name=’url’) 
    # path('<int:pk>',views.SchoolDetailView.as_view(), name='school_detail'),
    # path('school<int:pk>',views.SchoolDetailView.as_view(), name='school_detail'),
    # path('school/<int:pk>',views.SchoolDetailView.as_view(), name='school_detail'),
    path('school=<int:pk>',views.SchoolDetailView.as_view(), name='school_detail'),
    # path(‘pagename=<int:pk>’,views.ViewClassName.as_view(), name=’url’) 
    path('delete=<int:pk>' , views.SchoolDeleteView.as_view() , name='delete'),
    path('school_updation_success',views.school_updation_success, name='school_updation_success'),
    # path(‘pagename=<int:pk>’,views.ViewClassName.as_view(), name=’url’) 
    path('update=<int:pk>' , views.SchoolUpdateView.as_view() , name='update'),
    path('signup' , views.view_signup , name='signup'),
    path('signin' , views.view_signin , name='signin'),
    path('signout' , views.view_signout , name='signout'),
    path('image_upload' , views.view_image_upload , name='image_upload'),
    path('image_download' , views.view_image_download , name='image_download'),
    path('fetch_api' , views.view_fetch_api , name='fetch_api'),
    path('share_school_api' , views.share_school_api, name='share_school_api'),
    path('share_schools_by_location/<str:loc>' , views.share_schools_by_location , name='share_schools_by_location'),
    path('add_new_school',views.add_new_school, name='add_new_school'),
]

if settings.DEBUG: 
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 