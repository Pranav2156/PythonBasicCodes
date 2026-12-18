from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView

from .models import Item


class ItemListView(ListView):
    model = Item
    template_name = 'item_list.html'
    context_object_name = 'items'


class ItemDetailView(DetailView):
    model = Item
    template_name = 'item_detail.html'


class ItemCreateView(CreateView):
    model = Item
    fields = '__all__'
    template_name = 'item_form.html'
    success_url = reverse_lazy('item_list')
