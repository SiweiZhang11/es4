from django.db import models
from django.urls import reverse
from django.utils import timezone

from games.models import Game


class PostQuerySet(models.QuerySet):
    def live(self):
        """Published posts whose publication time has arrived."""
        return self.filter(is_published=True, published_at__lte=timezone.now())


class Post(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=160, unique=True)
    summary = models.CharField(max_length=240)
    body = models.TextField(help_text='Leave a blank line between paragraphs.')
    game = models.ForeignKey(Game, null=True, blank=True, on_delete=models.SET_NULL, related_name='posts')
    published_at = models.DateTimeField(
        default=timezone.now, help_text='Pick a future time to schedule the post.'
    )
    is_published = models.BooleanField(default=True)

    objects = PostQuerySet.as_manager()

    class Meta:
        ordering = ['-published_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('news:detail', args=[self.slug])

    @property
    def visible_game(self):
        """The related game, unless it is hidden from the site."""
        return self.game if self.game and self.game.is_published else None
