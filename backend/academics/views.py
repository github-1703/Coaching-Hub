from rest_framework import viewsets
from .models import Grade, Subject, Batch, Enrollment
from .serializers import(GradeSerializer, SubjectSerializer, BatchSerializer, EnrollmentSerializer)


class GradeViewSet(viewsets.ModelViewSet):
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

class BatchViewSet(viewsets.ModelViewSet):
    queryset= Batch.objects.all()
    serializer_class= BatchSerializer

class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset= Enrollment.objects.all()
    serializer_class= EnrollmentSerializer  
    