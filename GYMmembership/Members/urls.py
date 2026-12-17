from django.urls import path

from .views import MemberCreateView, MemberDetailView, MemberListView

urlpatterns = [
    path('', MemberListView.as_view(), name='member_list'),
    path('add/', MemberCreateView.as_view(), name='member_add'),
    path('<int:pk>/', MemberDetailView.as_view(), name='member_detail'),
]
