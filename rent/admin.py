from django.contrib import admin
from .models import RentRecord

@admin.register(RentRecord)
class RentRecordAdmin(admin.ModelAdmin):
    list_display = ('tenant', 'month', 'year', 'amount_due', 'amount_paid', 'status', 'due_date')
    list_filter = ('status', 'month', 'year', 'payment_mode')
    search_fields = ('tenant__user__username', 'tenant__user__first_name')
