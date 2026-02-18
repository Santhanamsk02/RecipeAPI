from django.urls import path
from myapp import views


urlpatterns = [
    path('', views.home),
    path('api/recipes/',views.get_data),
    path('api/recipes/search/',views.get_search)
]
