from django.contrib import admin
from django.urls import path
# import include() 
from django.conf.urls import include
# import settings 
from django.conf import settings 
# import static 
from django.conf.urls.static import static 

urlpatterns = [
    path('admin/', admin.site.urls),
    # include the application's urls.py file in here 
    # path('URLPattern/' , include('appname.urls')),
    path('mydjangoapp/' , include('mydjangoapp.urls')),
    path('cbv_app/' , include('cbv_app.urls')),
]

if settings.DEBUG: 
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 