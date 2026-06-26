"""
URL configuration for LittleLemon project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # User registration + token authentication (provided by Djoser)
    #   POST /auth/users/            -> register a new user
    #   POST /auth/token/login/      -> obtain auth token
    #   POST /auth/token/logout/     -> destroy auth token
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),

    # Restaurant app: home page + menu/booking APIs
    path('', include('restaurant.urls')),
]
