from django.contrib import admin
from .models import Tenant

@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    list_display = ('user', 'bed', 'join_date', 'is_active')
    list_filter = ('is_active', 'join_date')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')
