from django.contrib import admin
from .models import Room, Bed

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'room_type', 'floor', 'total_beds', 'available_beds', 'is_active')
    list_filter = ('room_type', 'floor', 'is_active')

@admin.register(Bed)
class BedAdmin(admin.ModelAdmin):
    list_display = ('bed_number', 'room', 'is_occupied')
    list_filter = ('is_occupied', 'room__room_type')
