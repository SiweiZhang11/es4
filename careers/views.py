from django.views.generic import DetailView, ListView

from .models import Job


class JobListView(ListView):
    queryset = Job.objects.open()
    context_object_name = 'jobs'
    template_name = 'careers/list.html'


class JobDetailView(DetailView):
    queryset = Job.objects.open()
    context_object_name = 'job'
    template_name = 'careers/detail.html'
