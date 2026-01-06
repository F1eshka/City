from django.contrib import admin
from django.urls import path, re_path
from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('history/people/', views.history_people),
    path('history/photos/', views.history_photos),

    
    re_path(r'^news.*', views.news),
    re_path(r'^management.*', views.management),
    re_path(r'^facts.*', views.facts),
    re_path(r'^contacts.*', views.contacts),
    
    re_path(r'^history.*', views.history),

    path('', views.home),
]
