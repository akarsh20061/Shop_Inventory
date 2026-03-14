from django.contrib import admin
from django.urls import path
from inventory.views import home , update_product, add_product  # Humara view import kiya

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # Khali path ('') matlab home page
    path('update/<int:pk>/', update_product, name='update'),
    path('add/', add_product, name='add_new'),
]