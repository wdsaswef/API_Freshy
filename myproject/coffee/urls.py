from django.contrib import admin
from django.urls import path
from .views import BuyCoffeeView, index_view 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index_view, name='home'),
    path('buy/', BuyCoffeeView.as_view(), name='buy_coffee'),
]
