from django.contrib import admin
from django.http import HttpResponse
from django.urls import path, include


def home(request):
    return HttpResponse(
        "<h1>Obsequio</h1><p>Welcome! Use <a href='/api/tasks/'>/api/tasks/</a> to create tasks.</p>",
        content_type='text/html',
    )


urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api/', include('tasks.urls')),
]
