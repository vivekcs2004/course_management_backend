from django.db import models

# Create your models here.
# * Create a Django project and app
# * Design a couse model (title, duration, fee, level)
# * Implement Create and List operations using Serializer
# * Use APIView for API implementation
# * Test the APIs
class Course(models.Model):

    title = models.CharField(max_length=200,unique=True)

    duration = models.CharField(max_length=200)

    fee = models.PositiveIntegerField()

    level = models.CharField(max_length=200)

    def __str__(self):
        return self.title