from django.contrib import admin
from .models import Patient, Insurer, Doctor, InsurerPatient

class InsurerPatientInline(admin.TabularInline):
    model = InsurerPatient
    extra = 0

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    # Usa solo campos que existan en tu modelo
    list_display = ('document_number', 'first_name', 'last_name', 'email')
    search_fields = ('document_number', 'first_name', 'last_name', 'email')
    list_filter = ('sex',)
    inlines = [InsurerPatientInline]

@admin.register(Insurer)
class InsurerAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email')
    search_fields = ('name', 'phone', 'email')
    inlines = [InsurerPatientInline]

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'specialty', 'email')
    search_fields = ('first_name', 'last_name', 'specialty', 'email')
