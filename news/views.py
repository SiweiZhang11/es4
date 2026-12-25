from django.views.generic import DetailView, ListView

from .models import Post


class PostListView(ListView):
    context_object_name = 'posts'
    template_name = 'news/list.html'
    paginate_by = 10

    def get_queryset(self):
        return Post.objects.live().select_related('game')


class PostDetailView(DetailView):
    context_object_name = 'post'
    template_name = 'news/detail.html'

    def get_queryset(self):
        return Post.objects.live().select_related('game')
