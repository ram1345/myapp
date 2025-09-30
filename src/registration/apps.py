from django.apps import AppConfig


class RegistrationConfig(AppConfig):
    default_auto_field: str = 'django.db.models.BigAutoField'
    name = 'registration'
    
    def ready(self):
        # import registration.signals  # Import signals when app is ready
        pass
