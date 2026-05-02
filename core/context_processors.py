# core/context_processors.py
from .models import SiteInfo

def site_info(request):
    try:
        info = SiteInfo.objects.latest('updated_at')
    except SiteInfo.DoesNotExist:
        info = None
    return {'site_info': info}