from django.apps import AppConfig


class InfoHRMApiConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "infohrm_api"

    def ready(self):
        from django.urls import include, path

        from infohrm.urls import urlpatterns

        urlpatterns.append(
            path("api/", include("infohrm_api.urls")),
        )
        super().ready()
