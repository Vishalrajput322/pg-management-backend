from django.db import models
from django.conf import settings
from rooms.models import Bed


class Tenant(models.Model):
    class IDType(models.TextChoices):
        AADHAR = 'AADHAR', 'Aadhar Card'
        PAN = 'PAN', 'PAN Card'
        PASSPORT = 'PASSPORT', 'Passport'
        VOTER = 'VOTER', 'Voter ID'

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tenant_profile'
    )
    bed = models.OneToOneField(
        Bed, on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='current_tenant'
    )
    # Personal Info
    date_of_birth = models.DateField(null=True, blank=True)
    permanent_address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)

    # ID Proof
    id_type = models.CharField(max_length=20, choices=IDType.choices)
    id_number = models.CharField(max_length=50)
    id_document = models.FileField(upload_to='id_docs/', null=True, blank=True)

    # Stay Details
    join_date = models.DateField()
    expected_leave_date = models.DateField(null=True, blank=True)
    actual_leave_date = models.DateField(null=True, blank=True)
    security_deposit = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)

    # Emergency Contact
    emergency_contact_name = models.CharField(max_length=100, blank=True)
    emergency_contact_phone = models.CharField(max_length=15, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.bed}"