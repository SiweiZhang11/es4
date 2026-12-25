from django.db import models


class ContactMessage(models.Model):
    class Topic(models.TextChoices):
        GENERAL = 'general', 'Something general'
        SUPPORT = 'support', 'Help with a game'
        PRESS = 'press', 'Press and creators'
        JOBS = 'jobs', 'Working here'

    name = models.CharField(max_length=100)
    email = models.EmailField()
    topic = models.CharField(max_length=20, choices=Topic, default=Topic.GENERAL)
    message = models.TextField(max_length=4000)
    created_at = models.DateTimeField(auto_now_add=True)
    is_handled = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name}: {self.get_topic_display()}'
