from django.db import models

# Create your models here.


SEX_CHOICES = (('M', 'Male'), ('F', 'Female'), ('Other', 'Other'))


class Patient(models.Model):
    first_name = models.CharField(max_length=100)
    last_name  = models.CharField(max_length=100)
    document_number = models.CharField(max_length=50, unique=True)
    birth_date = models.DateField(null=True, blank=True)
    sex = models.CharField(max_length=6, choices=SEX_CHOICES, null=True, blank=True)
    address = models.CharField(max_length=150, blank=True)
    phone   = models.CharField(max_length=50, blank=True)
    email   = models.EmailField(max_length=100, blank=True, null=True)

    # M:N con aseguradoras (a través de InsurerPatient)
    insurers = models.ManyToManyField(
        'Insurer', through='InsurerPatient', related_name='patients', blank=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        db_table = 'patients'
        verbose_name = 'paciente'
        verbose_name_plural = 'pacientes'


class Insurer(models.Model):
    name  = models.CharField(max_length=100)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'insurers'
        verbose_name = 'aseguradora'
        verbose_name_plural = 'aseguradoras'


class Doctor(models.Model):
    first_name = models.CharField(max_length=100)
    last_name  = models.CharField(max_length=100)
    specialty  = models.CharField(max_length=100, blank=True)
    phone      = models.CharField(max_length=50, blank=True)
    email      = models.EmailField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Dr(a). {self.first_name} {self.last_name}"

    class Meta:
        db_table = 'doctors'
        verbose_name = 'doctor'
        verbose_name_plural = 'doctores'


class InsurerPatient(models.Model):
    STATUS_CHOICES = (('Active', 'Active'), ('Expired', 'Expired'))

    patient = models.ForeignKey('Patient', on_delete=models.CASCADE)
    insurer = models.ForeignKey('Insurer', on_delete=models.CASCADE)
    policy_number = models.CharField(max_length=50)
    status = models.CharField(max_length=7, choices=STATUS_CHOICES, default='Active')
    start_date = models.DateField(null=True, blank=True)
    end_date   = models.DateField(null=True, blank=True)

    class Meta:
        db_table = 'insurers_patients'
        verbose_name = 'póliza paciente'
        verbose_name_plural = 'pólizas pacientes'
        unique_together = ('patient', 'insurer', 'policy_number')

    def __str__(self):
        return f"{self.patient} · {self.insurer} · {self.policy_number}"
