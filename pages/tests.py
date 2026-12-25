from datetime import timedelta
from io import StringIO

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from careers.models import Job
from games.models import Game
from news.models import Post

from .models import ContactMessage

CONTACT = {'name': 'Sam', 'email': 'sam@example.com', 'topic': 'general', 'message': 'Hello'}


class EmptySiteTests(TestCase):
    def test_pages_work_without_content(self):
        for name in ['pages:home', 'pages:about', 'pages:contact', 'games:list', 'news:list', 'careers:list']:
            with self.subTest(name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_unknown_page_uses_custom_404(self):
        self.assertContains(self.client.get('/nope/'), 'fell off the map', status_code=404)


class SiteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_demo', stdout=StringIO())

    def test_every_page_renders(self):
        self.assertContains(self.client.get(reverse('pages:home')), 'Soup Kingdom')
        for item in [*Game.objects.all(), *Post.objects.all(), *Job.objects.all()]:
            with self.subTest(item):
                self.assertContains(self.client.get(item.get_absolute_url()), item.title)

    def test_every_illustration_renders(self):
        game = Game.objects.first()
        for illustration in Game.Illustration.values:
            with self.subTest(illustration):
                Game.objects.filter(pk=game.pk).update(illustration=illustration)
                self.assertContains(self.client.get(game.get_absolute_url()), 'class="art"')

    def test_seeding_again_keeps_edits(self):
        Game.objects.filter(slug='moonmail').update(tagline='Edited')
        counts = Game.objects.count(), Post.objects.count(), Job.objects.count()
        call_command('seed_demo', stdout=StringIO())
        self.assertEqual(counts, (Game.objects.count(), Post.objects.count(), Job.objects.count()))
        self.assertEqual(Game.objects.get(slug='moonmail').tagline, 'Edited')

    def test_games_filter_by_status(self):
        response = self.client.get(reverse('games:list'), {'status': 'coming-soon'})
        self.assertEqual([g.slug for g in response.context['games']], ['wobble-grand-prix'])
        response = self.client.get(reverse('games:list'), {'status': 'rubbish'})
        self.assertEqual(len(response.context['games']), 5)

    def test_hidden_game_is_not_linked_anywhere(self):
        game = Game.objects.get(slug='hush-volcano')
        Game.objects.filter(pk=game.pk).update(is_published=False)
        self.assertEqual(self.client.get(game.get_absolute_url()).status_code, 404)
        for url in [reverse('pages:home'), reverse('games:list'), game.posts.get().get_absolute_url()]:
            with self.subTest(url):
                self.assertNotContains(self.client.get(url), game.get_absolute_url())

    def test_scheduled_and_unpublished_posts_are_hidden(self):
        post = Post.objects.first()
        for change in [{'published_at': timezone.now() + timedelta(days=1)}, {'is_published': False}]:
            with self.subTest(change):
                Post.objects.filter(pk=post.pk).update(**change)
                self.assertEqual(self.client.get(post.get_absolute_url()).status_code, 404)
                self.assertNotContains(self.client.get(reverse('news:list')), post.title)
                post.save()

    def test_closed_job_is_hidden(self):
        job = Job.objects.first()
        Job.objects.filter(pk=job.pk).update(is_open=False)
        self.assertEqual(self.client.get(job.get_absolute_url()).status_code, 404)

    def test_contact_saves_message(self):
        response = self.client.post(reverse('pages:contact'), CONTACT, follow=True)
        self.assertContains(response, 'Message received')
        self.assertEqual(ContactMessage.objects.get().email, 'sam@example.com')

    def test_contact_rejects_bad_input(self):
        response = self.client.post(reverse('pages:contact'), {**CONTACT, 'email': 'nope'})
        self.assertContains(response, 'was not sent')
        self.assertFalse(ContactMessage.objects.exists())

    def test_contact_drops_spam(self):
        self.client.post(reverse('pages:contact'), {**CONTACT, 'website': 'http://spam.example'})
        self.assertFalse(ContactMessage.objects.exists())

    def test_apply_link_prefills_contact_form(self):
        response = self.client.get(reverse('pages:contact'), {'job': '2d-animator'})
        self.assertEqual(response.context['form'].initial['topic'], 'jobs')
        self.assertContains(response, 'the 2D animator role')

    def test_admin_pages_load(self):
        ContactMessage.objects.create(**CONTACT)
        self.client.force_login(get_user_model().objects.create_superuser('test-admin'))
        for model in ['games_game', 'games_platform', 'news_post', 'careers_job', 'pages_contactmessage']:
            with self.subTest(model):
                self.assertEqual(self.client.get(reverse(f'admin:{model}_changelist')).status_code, 200)
        for model in ['games_game', 'news_post', 'careers_job']:
            with self.subTest(model):
                self.assertEqual(self.client.get(reverse(f'admin:{model}_add')).status_code, 200)
