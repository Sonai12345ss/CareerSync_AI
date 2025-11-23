from django.db import models

class Destination(models.Model):
    firct_name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name