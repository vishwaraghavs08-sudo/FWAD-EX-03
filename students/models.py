from django.db import models


class Student(models.Model):
    """Represents a student record managed via Django CRUD operations."""

    name = models.CharField(max_length=100)
    register_number = models.IntegerField(unique=True)
    department = models.CharField(max_length=50)
    email = models.EmailField()

    class Meta:
        ordering = ["register_number"]

    def __str__(self):
        return f"{self.name} ({self.register_number})"
