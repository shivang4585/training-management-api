from rest_framework import serializers
from .models import vendor

class VendorSerializer(serializers.ModelSerializer):
    class Meta:
        model = vendor
        fields = '__all__'