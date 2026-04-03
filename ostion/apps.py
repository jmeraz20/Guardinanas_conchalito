from django.apps import AppConfig


class OstionConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'ostion'

    def ready(self):
        import ostion.signals
