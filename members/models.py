from django.db import models

class City_table(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
