from rest_framework import serializers
from .models import * 

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ['id', 'name']

class ColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Color
        fields = ['id', 'name']

class SmartphoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Smartphone
        fields = ['id', 'company', 'model_name', 'quantity', 'price', 
                  'color', 'hdd', 'ram', 'mah', 'camera_mp']
        
        # exclude - исключить
        # exclude = ['hdd', 'ram', 'mah']