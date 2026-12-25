from datetime import date, datetime, timezone

from django.core.management.base import BaseCommand
from django.db import transaction

from careers.models import Job
from games.models import Game, Platform
from news.models import Post

GAMES = [
    {
        'slug': 'soup-kingdom', 'title': 'Soup Kingdom', 'colour': 'plum', 'order': 1, 'is_featured': True,
        'tagline': 'Your castle is a cooking pot. Dinner is at six.',
        'genre': 'Co-op cooking adventure', 'players': '1–4 players',
        'status': 'out-now', 'release_date': date(2026, 9, 17),
        'platforms': ['PC', 'Nintendo Switch', 'PlayStation 5', 'Xbox Series X|S'],
        'description': (
            'The King wants soup. The King always wants soup. Climb the towers, raid the pantry and get '
            'everything into the pot before the dinner bell.\n\n'
            'Every ingredient changes the castle. Drop in a chilli and the moat boils. Add too many onions and '
            'the guards cannot see you through the tears. Work out what helps, what hurts and who keeps '
            'throwing in the boots.\n\n'
            'Play alone with a helpful goose, or with up to three friends who are less helpful than the goose.'
        ),
    },
    {
        'slug': 'moonmail', 'title': 'Moonmail', 'colour': 'midnight', 'order': 2,
        'tagline': 'Small moons. Large parcels. One tired rocket.',
        'genre': 'Cosy delivery game', 'players': '1 player',
        'status': 'out-now', 'release_date': date(2025, 3, 6), 'platforms': ['PC', 'Nintendo Switch'],
        'description': (
            'You are the only postal worker for forty tiny moons. Load the rocket, plan your route and try to '
            'land gently, because somebody has ordered a piano.\n\n'
            'Each moon has one resident and one story. Deliver often enough and they start writing to each other.'
        ),
    },
    {
        'slug': 'big-small-dog', 'title': 'Big Small Dog', 'colour': 'teal', 'order': 3,
        'tagline': 'A very good dog of no fixed size.',
        'genre': 'Puzzle platformer', 'players': '1–2 players',
        'status': 'out-now', 'release_date': date(2024, 5, 23), 'platforms': ['PC', 'iOS', 'Android'],
        'description': (
            'Breathe in and Biscuit is as big as a bus. Breathe out and Biscuit fits in a teacup. Use both to '
            'cross gardens, rooftops and one extremely narrow library.\n\n'
            'In two-player mode, one of you is the dog and the other is the lead.'
        ),
    },
    {
        'slug': 'wobble-grand-prix', 'title': 'Wobble Grand Prix', 'colour': 'violet', 'order': 4,
        'tagline': 'Racing cars made entirely of jelly.',
        'genre': 'Party racer', 'players': '1–8 players',
        'status': 'coming-soon', 'release_date': date(2027, 4, 15),
        'platforms': ['PC', 'Nintendo Switch', 'PlayStation 5', 'Xbox Series X|S'],
        'description': (
            'Corners are harder when your car keeps going after you have stopped. Bounce off barriers, squeeze '
            'through gaps and try to reach the line with most of your dessert intact.\n\n'
            'Choose a flavour, choose a mould and bring up to seven rivals.'
        ),
    },
    {
        'slug': 'hush-volcano', 'title': 'Hush, Volcano', 'colour': 'indigo', 'order': 5,
        'tagline': 'Sing it to sleep before it wakes the village.',
        'genre': 'Rhythm game', 'players': '1–2 players',
        'status': 'in-development', 'release_date': None, 'platforms': ['PC'],
        'description': (
            'The volcano has had a long day. Play lullabies on whatever is lying around, keep the rhythm soft '
            'and watch for the rumble that means you hit a wrong note.\n\n'
            'We are still making this one. Follow the news page to hear how it is going.'
        ),
    },
]

POSTS = [
    {
        'slug': 'wobble-grand-prix-date', 'title': 'Wobble Grand Prix sets off on 15 April',
        'game': 'wobble-grand-prix', 'published_at': datetime(2026, 12, 10, 10, tzinfo=timezone.utc),
        'summary': 'Eight players, twelve tracks and a car that is legally a pudding.',
        'body': (
            'Wobble Grand Prix has a date. You can race it on 15 April 2027 on PC and consoles.\n\n'
            'Since we first showed it, the jelly has become much wobblier. Each car is now simulated as one '
            'soft body, so a hard knock on the left really does come out on the right.\n\n'
            'We will show the full list of tracks in the new year.'
        ),
    },
    {
        'slug': 'soup-kingdom-second-helpings', 'title': 'Second Helpings: a free update for Soup Kingdom',
        'game': 'soup-kingdom', 'published_at': datetime(2026, 11, 19, 10, tzinfo=timezone.utc),
        'summary': 'A new wing of the castle, six ingredients and a way to turn the goose down.',
        'body': (
            'Second Helpings adds the Cold Larder, a frozen wing where nothing boils without a plan.\n\n'
            'There are six new ingredients, including the first one that argues back.\n\n'
            'You also asked for a goose volume control. It is in the audio settings, and the goose has been told.'
        ),
    },
    {
        'slug': 'why-the-volcano-hums', 'title': 'Why the volcano hums',
        'game': 'hush-volcano', 'published_at': datetime(2026, 10, 8, 10, tzinfo=timezone.utc),
        'summary': 'How we replaced a timing bar with a sound you can feel.',
        'body': (
            'Early versions of Hush, Volcano had a timing bar at the bottom of the screen. Everybody watched '
            'the bar and nobody watched the volcano.\n\n'
            'So we took it away. Now the volcano hums the beat, and the ground moves with it. You can play by '
            'ear, by eye or by the rumble in the controller.\n\n'
            'It also means that you can finish the game with the sound off, which was the goal from the start.'
        ),
    },
]

JOBS = [
    {
        'slug': 'gameplay-programmer', 'title': 'Gameplay programmer', 'team': 'Code',
        'location': 'Remote', 'contract': 'full-time',
        'summary': 'Make jelly behave like jelly, then make it fun to drive.',
        'description': (
            'You will own player-facing features on Wobble Grand Prix, from first prototype to final polish.\n\n'
            'You should be comfortable in C# or C++, happy to throw a prototype away and able to explain a '
            'physics bug to an artist.'
        ),
    },
    {
        'slug': '2d-animator', 'title': '2D animator', 'team': 'Art',
        'location': 'Remote', 'contract': 'fixed-term',
        'summary': 'Give a sleepy volcano a personality.',
        'description': (
            'You will animate the volcano and the villagers of Hush, Volcano over a twelve-month contract.\n\n'
            'Send us a reel that shows timing and character. Student and personal work both count.'
        ),
    },
]


class Command(BaseCommand):
    help = 'Add invented sample games, news and jobs. Entries that already exist are left as they are.'

    @transaction.atomic
    def handle(self, *args, **options):
        added = 0
        games = {}
        for data in GAMES:
            data = dict(data)
            platforms = data.pop('platforms')
            slug = data.pop('slug')
            game, created = Game.objects.get_or_create(slug=slug, defaults={**data, 'illustration': slug})
            if created:
                game.platforms.set([Platform.objects.get_or_create(name=name)[0] for name in platforms])
            games[slug] = game
            added += created
        for data in POSTS:
            defaults = {**data, 'game': games[data['game']]}
            added += Post.objects.get_or_create(slug=data['slug'], defaults=defaults)[1]
        for data in JOBS:
            added += Job.objects.get_or_create(slug=data['slug'], defaults=data)[1]
        self.stdout.write(self.style.SUCCESS(f'Added {added} sample entries.'))
