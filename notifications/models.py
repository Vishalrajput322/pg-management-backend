from django.db import models
from django.conf import settings


class Notification(models.Model):
    class NotifType(models.TextChoices):
        RENT_DUE = 'RENT_DUE', 'Rent Due'
        RENT_OVERDUE = 'RENT_OVERDUE', 'Rent Overdue'
        COMPLAINT_UPDATE = 'COMPLAINT_UPDATE', 'Complaint Update'
        GENERAL = 'GENERAL', 'General'
        ANNOUNCEMENT = 'ANNOUNCEMENT', 'Announcement'

    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    title = models.CharField(max_length=200)
    message = models.TextField()
    notif_type = models.CharField(max_length=20, choices=NotifType.choices)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} → {self.recipient.username}"