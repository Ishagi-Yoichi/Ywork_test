from rest_framework import serializers
from .models import department , employee , leaveApplication

class DpSerializers(serializers.ModelSerializer):
    class Meta:
        model = department
        fields = '__all__'


class EmpSerializers(serializers.ModelSerializer):
    class Meta:
        model = employee
        fields = '__all__'

class LeaveSerializers(serializers.ModelSerializer):
    class Meta:
        model = leaveApplication
        fields = '__all__'