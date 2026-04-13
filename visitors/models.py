from django.db import models
from tenants.models import Tenant


class VisitorLog(models.Model):
    visiting_tenant = models.ForeignKey(
        Tenant, on_delete=models.CASCADE, related_name='visitors'
    )
    visitor_name = models.CharField(max_length=100)
    visitor_phone = models.CharField(max_length=15, blank=True)
    visitor_id_number = models.CharField(max_length=50, blank=True)
    purpose = models.CharField(max_length=200, blank=True)
    check_in = models.DateTimeField(auto_now_add=True)
    check_out = models.DateTimeField(null=True, blank=True)
    approved_by = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ['-check_in']

    def __str__(self):
        return f"{self.visitor_name} → {self.visiting_tenant} @ {self.check_in:%d %b %Y %H:%M}"