from django.contrib import admin

from .models import Member, MembershipType

admin.site.register(MembershipType)
admin.site.register(Member)
