from django.contrib import admin
from django.utils import timezone

from AccountApp.models import Doctor
from .models import Appointment, Status


# Rend le modèle Doctor visible dans l'admin (section ACCOUNTAPP)
if not admin.site.is_registered(Doctor):
    admin.site.register(Doctor)


@admin.action(description='Confirmer')
def confirmed_appointment(modeladmin, request, queryset):
    updated = queryset.update(status=Status.CONFIRMED)
    modeladmin.message_user(request, f"{updated} rendez-vous confirmé(s).")


class DateAppointmentFilter(admin.SimpleListFilter):
    """Filtre 'Date de rendez-vous' : Today / Upcoming / Past"""

    title = 'Date de rendez-vous'
    parameter_name = 'appointment_period'

    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('upcoming', 'Upcoming'),
            ('past', 'Past'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        elif self.value() == 'upcoming':
            return queryset.filter(appointment_date__date__gt=today)
        elif self.value() == 'past':
            return queryset.filter(appointment_date__date__lt=today)
        return queryset


@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):
    list_display = (
        'id',
        'reason',
        'status',
        'duration_minutes',
        'appointment_date',
        'doctor',
        'patient',
    )
    list_editable = ('status',)
    list_filter = ('status', DateAppointmentFilter)
    search_fields = ('reason',)
    ordering = ('appointment_date',)
    actions = [confirmed_appointment]