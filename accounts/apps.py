from django.apps import AppConfig
from django.db.models.signals import post_migrate

class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        from .models import Category  # Import inside ready() ✅
        from django.db.models.signals import post_migrate

        def create_default_categories(sender, **kwargs):
            if sender.name == self.name:  # Only for this app
                default_categories = ['Photos', 'Documents', 'Projects', 'Travel']
                for name in default_categories:
                    Category.objects.get_or_create(name=name)

        post_migrate.connect(create_default_categories, sender=self)
