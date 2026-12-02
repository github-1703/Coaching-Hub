from rest_framework import viewsets
from .models import Student 
from .serializers import StudentSerializer

# Create your views here.
#single logic for all the operations like create, update, delete, list and retrieve
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().order_by("-created_at")
    serializer_class = StudentSerializer