# import rest_framework 
from rest_framework import serializers 
# import model 
from cbv_app.models import School

# define a class & inherit it from the serializers.ModelSerializer 
class SchoolSerializer(serializers.ModelSerializer): 
    # define an inner class - Meta 
    class Meta: 
        # define the model 
        # model = Model_Name 
        model = School
        # select the fields to render in the JSON 
        # fields = [‘model_field_1’ , ‘model_field_2’] 
        fields = ['name' , 'principal', 'location']