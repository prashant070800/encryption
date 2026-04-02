from django.urls import path
from .views import crypto_workbench

app_name = 'cryptoapp'

urlpatterns = [
    path('', crypto_workbench, name='home'),
]
