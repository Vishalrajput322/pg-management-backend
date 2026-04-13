from django.db import models
from django.conf import settings
from tenants.models import Tenant


class RentRecord(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        PAID = 'PAID', 'Paid'
        OVERDUE = 'OVERDUE', 'Overdue'
        PARTIAL = 'PARTIAL', 'Partial'

    class PaymentMode(models.TextChoices):
        CASH = 'CASH', 'Cash'
        UPI = 'UPI', 'UPI'
        BANK = 'BANK', 'Bank Transfer'
        CHEQUE = 'CHEQUE', 'Cheque'

    tenant = models.ForeignKey(
        Tenant, on_delete=models.CASCADE, related_name='rent_records'
    )
    month = models.PositiveIntegerField()   # 1–12
    year = models.PositiveIntegerField()
    amount_due = models.DecimalField(max_digits=8, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    due_date = models.DateField()
    paid_date = models.DateField(null=True, blank=True)
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.PENDING
    )
    payment_mode = models.CharField(
        max_length=10, choices=PaymentMode.choices,
        null=True, blank=True
    )
    collected_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('tenant', 'month', 'year')
        ordering = ['-year', '-month']

    @property
    def balance(self):
        return self.amount_due - self.amount_paid

    def __str__(self):
        return f"{self.tenant} - {self.month}/{self.year} ({self.status})"


class RentReceipt(models.Model):
    rent_record = models.OneToOneField(
        RentRecord, on_delete=models.CASCADE, related_name='receipt'
    )
    receipt_number = models.CharField(max_length=20, unique=True)
    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Receipt #{self.receipt_number}"