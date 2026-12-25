from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = f'{settings.COMPANY_NAME} admin'
admin.site.site_title = f'{settings.COMPANY_NAME} admin'
admin.site.index_title = 'Site content'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('games/', include('games.urls')),
    path('news/', include('news.urls')),
    path('careers/', include('careers.urls')),
    path('', include('pages.urls')),
]

# Serves uploads in development only; this is a no-op when DEBUG is off.
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
