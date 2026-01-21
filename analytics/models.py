from django.db import models

class Student(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    enrolled_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.full_name


class SQLTask(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    correct_query = models.TextField()
    difficulty = models.IntegerField(default=1)  # 1–5

    def __str__(self):
        return self.title


class Submission(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    task = models.ForeignKey(SQLTask, on_delete=models.CASCADE)
    submitted_query = models.TextField()
    is_correct = models.BooleanField(default=False)
    attempts = models.IntegerField(default=1)
    time_spent = models.FloatField(help_text="Time in seconds")
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.task}"