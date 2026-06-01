from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.shortcuts import redirect
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('projects:project_list')),
    path('users/', include('users.urls')),
    path('projects/', include('projects.urls')),
    # Alias for the wording used in the final project checklist.
    path('project/list/', lambda request: redirect('projects:project_list')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
