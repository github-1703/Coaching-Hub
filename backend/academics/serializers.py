from rest_framework import serializers
from .models import Grade, Subject, Batch, Enrollment


class GradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grade
        fields = "__all__"


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = "__all__"


class BatchSerializer(serializers.ModelSerializer):
    subject_names = serializers.SlugRelatedField(
        many=True,
        read_only=True,
        slug_field="name",
        source="subjects"
    )
    
    class Meta:
        model = Batch
        fields = "__all__"


class EnrollmentSerializer(serializers.ModelSerializer):
    
    #name of the student and batch is read-only and will be displayed in the API response                        
    student_name = serializers.CharField(
        source="student.name",
        read_only=True
    )
    
    
    batch_name = serializers.CharField(
        source="batch.name",
        read_only=True
    )
    
    class Meta:
        model = Enrollment
        fields = "__all__"
        read_only_fields = ["id", "joined_on"]