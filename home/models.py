from django.db import models

# Create your models here.
class Home(models.Model):
    name = models.CharField(max_length = 252)
    student_id = models.CharField(max_length = 12, unique = True)
    is_present = models.BooleanField(default = False)
    date = models.DateTimeField(auto_now_add = True)
