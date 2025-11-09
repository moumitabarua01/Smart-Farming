from django.db import models
from django.utils import timezone


class CropPlot(models.Model):
    """Represents a crop plot/field"""
    name = models.CharField(max_length=100)
    crop_type = models.CharField(max_length=100, default="General")
    area = models.DecimalField(max_digits=10, decimal_places=2, help_text="Area in square meters")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.crop_type}"
    
    class Meta:
        ordering = ['-created_at']


class SoilMoistureSensor(models.Model):
    """Soil moisture sensor for each plot"""
    plot = models.OneToOneField(CropPlot, on_delete=models.CASCADE, related_name='moisture_sensor')
    current_moisture = models.DecimalField(max_digits=5, decimal_places=2, default=0, help_text="Moisture percentage")
    threshold = models.DecimalField(max_digits=5, decimal_places=2, default=30, help_text="Minimum moisture threshold")
    is_active = models.BooleanField(default=True)
    last_reading = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Moisture Sensor - {self.plot.name}"


class IrrigationValve(models.Model):
    """Solenoid valve for irrigation control"""
    STATUS_CHOICES = [
        ('ON', 'On'),
        ('OFF', 'Off'),
        ('AUTO', 'Auto'),
    ]
    
    plot = models.OneToOneField(CropPlot, on_delete=models.CASCADE, related_name='irrigation_valve')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='OFF')
    is_automated = models.BooleanField(default=True)
    last_activated = models.DateTimeField(null=True, blank=True)
    total_irrigation_time = models.DurationField(default=timezone.timedelta(0))
    
    def __str__(self):
        return f"Valve - {self.plot.name} ({self.status})"


class WaterLevelSensor(models.Model):
    """Water level sensor for the central pipeline"""
    current_level = models.DecimalField(max_digits=5, decimal_places=2, default=0, help_text="Water level percentage")
    threshold = models.DecimalField(max_digits=5, decimal_places=2, default=50, help_text="Minimum water level threshold")
    is_active = models.BooleanField(default=True)
    last_reading = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Water Level: {self.current_level}%"


class DeepWellMotor(models.Model):
    """Deep well motor control"""
    STATUS_CHOICES = [
        ('ON', 'On'),
        ('OFF', 'Off'),
        ('AUTO', 'Auto'),
    ]
    
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='OFF')
    is_automated = models.BooleanField(default=True)
    last_activated = models.DateTimeField(null=True, blank=True)
    total_runtime = models.DurationField(default=timezone.timedelta(0))
    
    def __str__(self):
        return f"Deep Well Motor ({self.status})"


class PlantObservation(models.Model):
    """AI-based plant observation and disease detection"""
    STATUS_CHOICES = [
        ('HEALTHY', 'Healthy'),
        ('DISEASE', 'Disease Detected'),
        ('PEST', 'Pest Infestation'),
        ('NUTRIENT', 'Nutrient Deficiency'),
        ('WARNING', 'Warning'),
    ]
    
    plot = models.ForeignKey(CropPlot, on_delete=models.CASCADE, related_name='observations')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='HEALTHY')
    issue_description = models.TextField(blank=True)
    detected_at = models.DateTimeField(auto_now_add=True)
    image_url = models.URLField(blank=True, null=True)
    recommendation = models.TextField(blank=True)
    is_resolved = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.plot.name} - {self.status} ({self.detected_at.strftime('%Y-%m-%d')})"
    
    class Meta:
        ordering = ['-detected_at']


class IrrigationLog(models.Model):
    """Log of irrigation activities"""
    plot = models.ForeignKey(CropPlot, on_delete=models.CASCADE, related_name='irrigation_logs')
    valve = models.ForeignKey(IrrigationValve, on_delete=models.CASCADE)
    started_at = models.DateTimeField()
    ended_at = models.DateTimeField(null=True, blank=True)
    duration = models.DurationField(null=True, blank=True)
    triggered_by = models.CharField(max_length=20, choices=[('AUTO', 'Automatic'), ('MANUAL', 'Manual')], default='AUTO')
    
    def __str__(self):
        return f"Irrigation - {self.plot.name} ({self.started_at.strftime('%Y-%m-%d %H:%M')})"
    
    class Meta:
        ordering = ['-started_at']


class SolarPower(models.Model):
    """Solar power generation data"""
    current_generation = models.DecimalField(max_digits=10, decimal_places=2, default=0, help_text="Current power in kW")
    daily_generation = models.DecimalField(max_digits=10, decimal_places=2, default=0, help_text="Daily generation in kWh")
    total_generation = models.DecimalField(max_digits=10, decimal_places=2, default=0, help_text="Total generation in kWh")
    grid_export = models.DecimalField(max_digits=10, decimal_places=2, default=0, help_text="Power exported to grid in kW")
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Solar: {self.current_generation} kW"
