from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from datetime import timedelta
from .models import (
    CropPlot, SoilMoistureSensor, IrrigationValve, 
    WaterLevelSensor, DeepWellMotor, PlantObservation,
    IrrigationLog, SolarPower
)


def dashboard(request):
    """Main dashboard view"""
    # Get all plots
    plots = CropPlot.objects.all()
    
    # Get or create sensors and valves for each plot
    for plot in plots:
        SoilMoistureSensor.objects.get_or_create(plot=plot)
        IrrigationValve.objects.get_or_create(plot=plot)
    
    # Get system statistics
    total_plots = plots.count()
    active_irrigations = IrrigationValve.objects.filter(status='ON').count()
    
    # Get recent observations
    recent_observations = PlantObservation.objects.filter(is_resolved=False)[:5]
    
    # Get solar power data (create if doesn't exist)
    solar_power, _ = SolarPower.objects.get_or_create(id=1)
    
    # Get water level sensor (create if doesn't exist)
    water_level, _ = WaterLevelSensor.objects.get_or_create(id=1)
    
    # Get deep well motor (create if doesn't exist)
    motor, _ = DeepWellMotor.objects.get_or_create(id=1)
    
    # Get recent irrigation logs
    recent_logs = IrrigationLog.objects.all()[:10]
    
    context = {
        'plots': plots,
        'total_plots': total_plots,
        'active_irrigations': active_irrigations,
        'recent_observations': recent_observations,
        'solar_power': solar_power,
        'water_level': water_level,
        'motor': motor,
        'recent_logs': recent_logs,
    }
    
    return render(request, 'farm/dashboard.html', context)


def irrigation_management(request):
    """Irrigation management page"""
    plots = CropPlot.objects.all()
    
    # Get or create sensors and valves for each plot
    for plot in plots:
        SoilMoistureSensor.objects.get_or_create(plot=plot)
        IrrigationValve.objects.get_or_create(plot=plot)
    
    # Get water level and motor
    water_level, _ = WaterLevelSensor.objects.get_or_create(id=1)
    motor, _ = DeepWellMotor.objects.get_or_create(id=1)
    
    context = {
        'plots': plots,
        'water_level': water_level,
        'motor': motor,
    }
    
    return render(request, 'farm/irrigation.html', context)


def plant_observer(request):
    """Plant observation and monitoring page"""
    plots = CropPlot.objects.all()
    observations = PlantObservation.objects.all().order_by('-detected_at')
    
    # Statistics
    healthy_count = observations.filter(status='HEALTHY').count()
    disease_count = observations.filter(status='DISEASE').count()
    pest_count = observations.filter(status='PEST').count()
    nutrient_count = observations.filter(status='NUTRIENT').count()
    
    context = {
        'plots': plots,
        'observations': observations,
        'healthy_count': healthy_count,
        'disease_count': disease_count,
        'pest_count': pest_count,
        'nutrient_count': nutrient_count,
    }
    
    return render(request, 'farm/observer.html', context)


@require_http_methods(["POST"])
def toggle_valve(request, plot_id):
    """Toggle irrigation valve on/off"""
    plot = get_object_or_404(CropPlot, id=plot_id)
    valve, _ = IrrigationValve.objects.get_or_create(plot=plot)
    
    if valve.status == 'ON':
        valve.status = 'OFF'
        # End irrigation log if exists
        active_log = IrrigationLog.objects.filter(plot=plot, ended_at__isnull=True).first()
        if active_log:
            active_log.ended_at = timezone.now()
            active_log.duration = active_log.ended_at - active_log.started_at
            active_log.save()
    else:
        valve.status = 'ON'
        valve.is_automated = False
        # Create irrigation log
        IrrigationLog.objects.create(
            plot=plot,
            valve=valve,
            started_at=timezone.now(),
            triggered_by='MANUAL'
        )
    
    valve.last_activated = timezone.now()
    valve.save()
    
    return JsonResponse({
        'success': True,
        'status': valve.status,
        'plot_name': plot.name
    })


@require_http_methods(["POST"])
def set_auto_mode(request, plot_id):
    """Set valve to automatic mode"""
    plot = get_object_or_404(CropPlot, id=plot_id)
    valve, _ = IrrigationValve.objects.get_or_create(plot=plot)
    
    valve.is_automated = True
    valve.status = 'AUTO'
    valve.save()
    
    return JsonResponse({
        'success': True,
        'status': valve.status,
        'plot_name': plot.name
    })


@require_http_methods(["POST"])
def toggle_motor(request):
    """Toggle deep well motor"""
    motor, _ = DeepWellMotor.objects.get_or_create(id=1)
    
    if motor.status == 'ON':
        motor.status = 'OFF'
    else:
        motor.status = 'ON'
    
    motor.last_activated = timezone.now()
    motor.save()
    
    return JsonResponse({
        'success': True,
        'status': motor.status
    })
