from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


def validate_appointment_date(appointment):
    date = appointment.appointment_date
    if date is None:
        return

    unchanged = not appointment._state.adding and Appointment.objects.filter(
        pk=appointment.pk, appointment_date=date
    ).exists()

    if not unchanged and date <= timezone.now():
        raise ValidationError("La date du rendez-vous ne peut pas être dans le passé.")


class Status(models.TextChoices):
    PENDING = 'PENDING', 'En attente'
    CONFIRMED = 'CONFIRMED', 'Confirmé'
    CANCELLED = 'CANCELLED', 'Annulé'


class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.FileField(upload_to='prescriptions/', blank=True, null=True)
    duration_minutes = models.PositiveIntegerField(default=30)
    appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE, related_name='appointments')
    patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, related_name='appointments')

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment'
            )
        ]
        ordering = ['appointment_date']

    def clean(self):
        super().clean()
        validate_appointment_date(self)