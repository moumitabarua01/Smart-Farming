from django.contrib import admin
from .models import (
    CropPlot, SoilMoistureSensor, IrrigationValve,
    WaterLevelSensor, DeepWellMotor, PlantObservation,
    IrrigationLog, SolarPower
)


@admin.register(CropPlot)
class CropPlotAdmin(admin.ModelAdmin):
    list_display = ['name', 'crop_type', 'area', 'created_at']
    list_filter = ['crop_type', 'created_at']
    search_fields = ['name', 'crop_type']


@admin.register(SoilMoistureSensor)
class SoilMoistureSensorAdmin(admin.ModelAdmin):
    list_display = ['plot', 'current_moisture', 'threshold', 'is_active', 'last_reading']
    list_filter = ['is_active']
    search_fields = ['plot__name']


@admin.register(IrrigationValve)
class IrrigationValveAdmin(admin.ModelAdmin):
    list_display = ['plot', 'status', 'is_automated', 'last_activated']
    list_filter = ['status', 'is_automated']
    search_fields = ['plot__name']


@admin.register(WaterLevelSensor)
class WaterLevelSensorAdmin(admin.ModelAdmin):
    list_display = ['current_level', 'threshold', 'is_active', 'last_reading']


@admin.register(DeepWellMotor)
class DeepWellMotorAdmin(admin.ModelAdmin):
    list_display = ['status', 'is_automated', 'last_activated']


@admin.register(PlantObservation)
class PlantObservationAdmin(admin.ModelAdmin):
    list_display = ['plot', 'status', 'detected_at', 'is_resolved']
    list_filter = ['status', 'is_resolved', 'detected_at']
    search_fields = ['plot__name', 'issue_description']
    date_hierarchy = 'detected_at'


@admin.register(IrrigationLog)
class IrrigationLogAdmin(admin.ModelAdmin):
    list_display = ['plot', 'started_at', 'ended_at', 'duration', 'triggered_by']
    list_filter = ['triggered_by', 'started_at']
    search_fields = ['plot__name']
    date_hierarchy = 'started_at'


@admin.register(SolarPower)
class SolarPowerAdmin(admin.ModelAdmin):
    list_display = ['current_generation', 'daily_generation', 'total_generation', 'grid_export', 'last_updated']
