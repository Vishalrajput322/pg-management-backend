from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom user model with role-based access.
    We extend AbstractUser so we keep all Django auth features
    (password hashing, login, permissions) but add our own fields.
    """

    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'        # PG Owner
        STAFF = 'STAFF', 'Staff'        # Manager/Helper
        TENANT = 'TENANT', 'Tenant'     # Guest/Resident

    role = models.CharField(
        max_length=10,
        choices=Role.choices,
        default=Role.TENANT
    )
    phone = models.CharField(max_length=15, unique=True, null=True, blank=True)
    profile_photo = models.ImageField(
        upload_to='profiles/', null=True, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Helper properties for clean permission checks
    @property
    def is_admin_user(self):
        return self.role == self.Role.ADMIN

    @property
    def is_staff_user(self):
        return self.role == self.Role.STAFF

    @property
    def is_tenant_user(self):
        return self.role == self.Role.TENANT

    def __str__(self):
        return f"{self.username} ({self.role})"