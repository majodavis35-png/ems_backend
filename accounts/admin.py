from django.contrib import admin
from .models import UserProfile

class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'department')
    search_fields = ('user__username', 'phone', 'department')
    list_filter = ('department',)

admin.site.register(UserProfile, UserProfileAdmin)
