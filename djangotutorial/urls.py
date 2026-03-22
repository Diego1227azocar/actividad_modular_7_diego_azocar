from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # 👇 TODO se delega a la app
    path('', include('app.urls')),
]