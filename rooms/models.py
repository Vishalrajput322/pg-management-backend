from django.db import models


class Room(models.Model):
    class RoomType(models.TextChoices):
        SINGLE = 'SINGLE', 'Single'
        DOUBLE = 'DOUBLE', 'Double'
        TRIPLE = 'TRIPLE', 'Triple'
        DORMITORY = 'DORM', 'Dormitory'

    room_number = models.CharField(max_length=10, unique=True)
    room_type = models.CharField(max_length=10, choices=RoomType.choices)
    floor = models.PositiveIntegerField(default=1)
    total_beds = models.PositiveIntegerField(default=1)
    rent_per_bed = models.DecimalField(max_digits=8, decimal_places=2)
    amenities = models.JSONField(default=list, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def available_beds(self):
        occupied = self.beds.filter(is_occupied=True).count()
        return self.total_beds - occupied

    def __str__(self):
        return f"Room {self.room_number} ({self.room_type})"


class Bed(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='beds')
    bed_number = models.CharField(max_length=10)
    is_occupied = models.BooleanField(default=False)

    class Meta:
        unique_together = ('room', 'bed_number')

    def __str__(self):
        return f"Bed {self.bed_number} - {self.room}"