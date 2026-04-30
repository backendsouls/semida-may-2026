from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('trigger/generator/', views.trigger_generator, name='trigger_generator'),
    path('trigger/<str:service_name>/', views.trigger_service, name='trigger_service'),
]
