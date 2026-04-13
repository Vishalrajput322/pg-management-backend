from django.contrib import admin
from .models import VisitorLog

@admin.register(VisitorLog)
class VisitorLogAdmin(admin.ModelAdmin):
    list_display = ('visitor_name', 'visiting_tenant', 'check_in', 'check_out', 'approved_by')
    list_filter = ('check_in', 'check_out')
    search_fields = ('visitor_name', 'visiting_tenant__user__username')
