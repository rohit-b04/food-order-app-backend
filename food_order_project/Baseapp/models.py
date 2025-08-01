from contextlib import nullcontext
from email.policy import default
from tokenize import blank_re

from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default = False, blank = True, null = True)

    def __str__(self):
        return title
