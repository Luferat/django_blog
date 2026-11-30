# core\urls.py

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LogoutView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Painel administrativo
    path('admin/', admin.site.urls),

    # Adiciona as URLS de 'blog' ao projeto
    path('', include('blog.urls')),

    # Logout / Sair da conta
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),
]

# URL da imagem do usuário, servida pelo Django, em desenvolvimento.
# Em produção, a imagem é servida pelo provedor.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
