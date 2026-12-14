# blog\context_processors.py

from django.contrib.sites.models import Site
from django.conf import settings


def site_globals(request):
    site = Site.objects.get_current()
    return {
        'ownername': settings.OWNERNAME,
        'show_aside': True,
        'site_name': site.name,
        'site_domain': site.domain,
        "is_admin": request.user.groups.filter(name="Administradores").exists(),
        "is_author": request.user.groups.filter(name="Autores").exists(),
        "is_modetator": request.user.groups.filter(name="Moderadores").exists(),
        "is_superuser": request.user.is_superuser,
    }
