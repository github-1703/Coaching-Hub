from django.db import models

# Create your models here.

from django.db import models


class Grade(models.Model):
    name = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Batch(models.Model):
    name = models.CharField(max_length=100)

    grade = models.ForeignKey(
        Grade,
        on_delete=models.PROTECT,
        related_name="batches"
    )

    subjects = models.ManyToManyField(
        Subject,
        related_name="batches"
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.grade.name}"


class Enrollment(models.Model):
    student = models.ForeignKey(
        "students.Student",
        on_delete=models.PROTECT,
        related_name="enrollments"
    )

    batch = models.ForeignKey(
        Batch,
        on_delete=models.PROTECT,
        related_name="enrollments"
    )

    joined_on = models.DateField(auto_now_add=True)
    left_on = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "batch"],
                condition=models.Q(is_active=True),
                name="unique_active_student_batch"
            )
        ]

    def __str__(self):
        return f"{self.student.name} - {self.batch.name}"
