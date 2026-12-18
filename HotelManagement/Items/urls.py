from django.urls import path

from .views import ItemCreateView, ItemDetailView, ItemListView

urlpatterns = [
    path('', ItemListView.as_view(), name='item_list'),
    path('add/', ItemCreateView.as_view(), name='item_add'),
    path('<int:pk>/', ItemDetailView.as_view(), name='item_detail'),
]
