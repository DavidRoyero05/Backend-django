from django.db import models

# Create your models here.


class Result(models.Model):
    sample    = models.ForeignKey('order.Sample', on_delete=models.CASCADE, related_name='results')
    parameter = models.ForeignKey('mytest.Parameter', on_delete=models.CASCADE, related_name='results')
    value = models.CharField(max_length=100, blank=True)
    result_date = models.DateTimeField(auto_now_add=True)
    doctor = models.ForeignKey('person.Doctor', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Resultado · Orden {self.sample.lab_order_id} · {self.parameter.name}"

    class Meta:
        db_table = 'results'
        verbose_name = 'resultado'
        verbose_name_plural = 'resultados'
        indexes = [models.Index(fields=['sample', 'parameter'])]
