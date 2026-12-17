from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView

from .models import Member


class MemberListView(ListView):
    model = Member
    template_name = 'member_list.html'
    context_object_name = 'members'


class MemberDetailView(DetailView):
    model = Member
    template_name = 'member_detail.html'


class MemberCreateView(CreateView):
    model = Member
    fields = '__all__'
    template_name = 'member_form.html'
    success_url = reverse_lazy('member_list')
