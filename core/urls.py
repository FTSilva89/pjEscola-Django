from django .urls import path
from .views import index

urlpatterns = [
    path('', index) # rota para o index.html
]