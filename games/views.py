from django.views.generic import DetailView, ListView

from .models import Game


class GameListView(ListView):
    context_object_name = 'games'
    template_name = 'games/list.html'

    def get_queryset(self):
        games = Game.objects.published()
        self.status = self.request.GET.get('status', '')
        if self.status not in Game.Status.values:
            self.status = ''
        return games.filter(status=self.status) if self.status else games

    def get_context_data(self, **kwargs):
        return super().get_context_data(status=self.status, statuses=Game.Status.choices, **kwargs)


class GameDetailView(DetailView):
    context_object_name = 'game'
    template_name = 'games/detail.html'

    def get_queryset(self):
        return Game.objects.published().prefetch_related('platforms')

    def get_context_data(self, **kwargs):
        return super().get_context_data(
            posts=self.object.posts.live()[:3],
            other_games=Game.objects.published().exclude(pk=self.object.pk)[:2],
            **kwargs,
        )
