from django.urls import path
from .views import BuyCoffeeView, index_view 

urlpatterns = [
    path('buy/', BuyCoffeeView.as_view(), name='buy_coffee'),
    path('home/', index_view, name='home'),
]