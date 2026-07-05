from django.db import models

# Create your models here.
class Group(models.Model):
    name = models.CharField(max_length = 100, unique = True)

    def __str__(self):
        return self.name

class Task(models.Model):
    status_choices = [
        ('in_progress', 'In progress'),
        ('done', 'Done'),
        ('postponed', 'Postponed')
    ]

    title = models.CharField(max_length = 200)
    description = models.TextField()
    status = models.CharField(
        max_length = 20,
        choices = status_choices,
        default = 'in_progress'
    )
    asisgned_user = models.CharField(max_length = 100)

    def __str__(self):
        return self.title
        