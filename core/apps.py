from django.apps import AppConfig
from django.apps import AppConfig
from .faq_utils import train_sklearn_model


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        import core.signals  # noqa
        
    def ready(self):
        train_sklearn_model()