from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):
# we want to display the name of the grade in the API response instead of the grade ID.
    grade_name= serializers.CharField(
        source="grade.name",
        read_only=True
    )
    class Meta:
        model=Student
        fields='__all__'
        read_only_fields=['id','created_at']