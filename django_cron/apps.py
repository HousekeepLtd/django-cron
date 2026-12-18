from django.apps import AppConfig


class DjangoCronConfig(AppConfig):
    name = 'django_cron'
    # The migrations create AutoField primary keys. Pin the field type so a project's
    # DEFAULT_AUTO_FIELD (BigAutoField by default from Django 6.0) can't make the
    # models drift from them.
    default_auto_field = 'django.db.models.AutoField'
