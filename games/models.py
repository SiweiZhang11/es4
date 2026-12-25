from django.db import models
from django.urls import reverse


class Platform(models.Model):
    name = models.CharField(max_length=40, unique=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class GameQuerySet(models.QuerySet):
    def published(self):
        return self.filter(is_published=True)


class Game(models.Model):
    class Status(models.TextChoices):
        OUT_NOW = 'out-now', 'Out now'
        COMING_SOON = 'coming-soon', 'Coming soon'
        IN_DEVELOPMENT = 'in-development', 'In development'

    class Colour(models.TextChoices):
        PLUM = 'plum', 'Plum'
        INDIGO = 'indigo', 'Indigo'
        TEAL = 'teal', 'Teal'
        OCEAN = 'ocean', 'Ocean'
        VIOLET = 'violet', 'Violet'
        MIDNIGHT = 'midnight', 'Midnight'

    class Illustration(models.TextChoices):
        """Built-in artwork: each value is a file in templates/art/."""

        DEFAULT = 'default', 'Generic'
        SOUP_KINGDOM = 'soup-kingdom', 'Soup Kingdom'
        MOONMAIL = 'moonmail', 'Moonmail'
        BIG_SMALL_DOG = 'big-small-dog', 'Big Small Dog'
        WOBBLE_GRAND_PRIX = 'wobble-grand-prix', 'Wobble Grand Prix'
        HUSH_VOLCANO = 'hush-volcano', 'Hush, Volcano'

    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120, unique=True)
    tagline = models.CharField(max_length=160)
    description = models.TextField(help_text='Leave a blank line between paragraphs.')
    genre = models.CharField(max_length=60)
    players = models.CharField(max_length=60, help_text='For example: 1–4 players')
    platforms = models.ManyToManyField(Platform, related_name='games', blank=True)
    status = models.CharField(max_length=20, choices=Status, default=Status.IN_DEVELOPMENT)
    release_date = models.DateField(null=True, blank=True)
    colour = models.CharField(max_length=10, choices=Colour, default=Colour.OCEAN)
    illustration = models.CharField(max_length=30, choices=Illustration, default=Illustration.DEFAULT)
    cover = models.ImageField(
        upload_to='games/',
        blank=True,
        help_text='Replaces the illustration. Use 4:3, at least 1200 × 900 pixels.',
    )
    trailer_url = models.URLField(blank=True)
    store_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False, help_text='The first featured game leads the home page.')
    is_published = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0, help_text='Lower numbers come first.')

    objects = GameQuerySet.as_manager()

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('games:detail', args=[self.slug])

    @property
    def art_template(self):
        return f'art/{self.illustration}.svg'
