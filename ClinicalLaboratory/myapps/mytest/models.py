from django.db import models

# Create your models here.


class Panel(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    estimated_time = models.IntegerField(null=True, blank=True, help_text='minutes')
    cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'panels'
        verbose_name = 'panel'
        verbose_name_plural = 'paneles'


class Test(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    sample_type = models.CharField(max_length=100, blank=True)
    estimated_time = models.IntegerField(null=True, blank=True, help_text='minutes')
    cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'tests'
        verbose_name = 'prueba'
        verbose_name_plural = 'pruebas'


class Parameter(models.Model):
    DATA_TYPE_CHOICES = (('Numeric', 'Numeric'), ('Text', 'Text'), ('Boolean', 'Boolean'))

    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name='parameters')
    name = models.CharField(max_length=100)
    unit = models.CharField(max_length=50, blank=True)
    reference_values = models.CharField(max_length=100, blank=True)
    data_type = models.CharField(max_length=7, choices=DATA_TYPE_CHOICES, default='Text')

    def __str__(self):
        return f"{self.test.name} · {self.name}"

    class Meta:
        db_table = 'parameters'
        verbose_name = 'parámetro'
        verbose_name_plural = 'parámetros'
        indexes = [models.Index(fields=['test', 'name'])]


class PanelTest(models.Model):
    panel = models.ForeignKey(Panel, on_delete=models.CASCADE)
    test  = models.ForeignKey(Test, on_delete=models.CASCADE)

    class Meta:
        db_table = 'panels_tests'
        verbose_name = 'prueba de panel'
        verbose_name_plural = 'pruebas de panel'
        unique_together = ('panel', 'test')

    def __str__(self):
        return f"{self.panel} · {self.test}"
