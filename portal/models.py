from django.db import models
from django.contrib.auth.models import User

class Result(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    marks = models.IntegerField()

    def _str_(self):
        return f"{self.student.username} - {self.subject}"


class Payment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.student.username} - ₹{self.amount}"
