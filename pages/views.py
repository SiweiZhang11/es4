from django.contrib import messages
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView

from games.models import Game
from news.models import Post

from .forms import ContactForm
from .models import ContactMessage


class HomeView(TemplateView):
    template_name = 'pages/home.html'

    def get_context_data(self, **kwargs):
        games = list(Game.objects.published())
        featured = next((game for game in games if game.is_featured), games[0] if games else None)
        return super().get_context_data(
            featured=featured,
            games=[game for game in games if game != featured][:4],
            posts=Post.objects.live().select_related('game')[:3],
            **kwargs,
        )


class AboutView(TemplateView):
    template_name = 'pages/about.html'


class ContactView(CreateView):
    form_class = ContactForm
    template_name = 'pages/contact.html'
    success_url = reverse_lazy('pages:contact')

    def form_valid(self, form):
        messages.success(self.request, 'Message received. Thanks for writing!')
        if form.is_spam:
            return redirect(self.success_url)
        return super().form_valid(form)
