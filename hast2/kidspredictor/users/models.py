from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100, unique=True)
    score = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.score} stars"
