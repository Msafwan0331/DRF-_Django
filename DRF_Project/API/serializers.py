from rest_framework import serializers
from .models import students


class studentsealizer(serializers.ModelSerializer):
    class Meta:
        model= students
        fields= "__all__"
