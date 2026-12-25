from django.db import models
from django.urls import reverse


class JobQuerySet(models.QuerySet):
    def open(self):
        return self.filter(is_open=True)


class Job(models.Model):
    class Contract(models.TextChoices):
        FULL_TIME = 'full-time', 'Full time'
        PART_TIME = 'part-time', 'Part time'
        FIXED_TERM = 'fixed-term', 'Fixed term'
        INTERNSHIP = 'internship', 'Internship'

    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120, unique=True)
    team = models.CharField(max_length=60)
    location = models.CharField(max_length=80)
    contract = models.CharField(max_length=20, choices=Contract, default=Contract.FULL_TIME)
    summary = models.CharField(max_length=240)
    description = models.TextField(help_text='Leave a blank line between paragraphs.')
    is_open = models.BooleanField(default=True)

    objects = JobQuerySet.as_manager()

    class Meta:
        ordering = ['team', 'title']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('careers:detail', args=[self.slug])
