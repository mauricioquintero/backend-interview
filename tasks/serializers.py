from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = "__all__"