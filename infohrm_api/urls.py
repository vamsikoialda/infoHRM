from django.urls import include, path

urlpatterns = [
    path("auth/", include("infohrm_api.api_urls.auth.urls")),
    path("asset/", include("infohrm_api.api_urls.asset.urls")),
    path("base/", include("infohrm_api.api_urls.base.urls")),
    path("employee/", include("infohrm_api.api_urls.employee.urls")),
    path("notifications/", include("infohrm_api.api_urls.notifications.urls")),
    path("payroll/", include("infohrm_api.api_urls.payroll.urls")),
    path("attendance/", include("infohrm_api.api_urls.attendance.urls")),
    path("leave/", include("infohrm_api.api_urls.leave.urls")),
]
