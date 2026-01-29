from django.contrib import admin
from django.urls import path
from health_check.views import audit_view,export_to_excel

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', audit_view, name='home'),
    path('export/', export_to_excel, name='export_excel'),
]