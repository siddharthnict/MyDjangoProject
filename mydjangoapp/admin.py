from django.contrib import admin
# import the models
from mydjangoapp.models import User, Customer, Product, Tag, Order

# Register your models here.
admin.site.register(User)
admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(Tag)
admin.site.register(Order)