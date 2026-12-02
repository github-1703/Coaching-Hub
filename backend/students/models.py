from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=100)
    
    grade=models.ForeignKey("academics.Grade",
                on_delete=models.PROTECT,related_name="students")
    
    school_name=models.CharField(max_length=100)
    phone_number=models.CharField(max_length=100)
    parent_name=models.CharField(max_length=100,blank=True)
    parent_phone_number=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    
