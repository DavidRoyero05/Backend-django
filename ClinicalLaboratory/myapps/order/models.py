from django.db import models

# Create your models here.




class LabOrder(models.Model):
    PRIORITY_CHOICES = (('Normal', 'Normal'), ('Urgent', 'Urgent'))
    STATUS_CHOICES   = (('Pending','Pending'), ('In_Progress','In_Progress'), ('Reported','Reported'))

    patient = models.ForeignKey('person.Patient', on_delete=models.PROTECT, related_name='orders')
    doctor  = models.ForeignKey('person.Doctor',  on_delete=models.PROTECT, related_name='orders', null=True, blank=True)
    order_date = models.DateTimeField(auto_now_add=True)
    priority   = models.CharField(max_length=6, choices=PRIORITY_CHOICES, default='Normal')
    status     = models.CharField(max_length=11, choices=STATUS_CHOICES, default='Pending')
    notes      = models.TextField(blank=True)

    # M:N con tests a través de tabla puente
    tests = models.ManyToManyField('mytest.Test', through='LabOrderTest', related_name='orders', blank=True)

    def __str__(self):
        return f"Orden #{self.id} · {self.patient}"

    class Meta:
        db_table = 'lab_orders'
        verbose_name = 'orden de laboratorio'
        verbose_name_plural = 'órdenes de laboratorio'
        ordering = ('-order_date',)


class LabOrderTest(models.Model):
    lab_order = models.ForeignKey(LabOrder, on_delete=models.CASCADE)
    test      = models.ForeignKey('mytest.Test', on_delete=models.CASCADE)

    class Meta:
        db_table = 'lab_orders_tests'
        verbose_name = 'prueba solicitada'
        verbose_name_plural = 'pruebas solicitadas'
        unique_together = ('lab_order', 'test')

    def __str__(self):
        return f"{self.lab_order} · {self.test}"


class Sample(models.Model):
    STATUS_CHOICES = (('Collected','Collected'), ('In_Progress','In_Progress'),
                      ('Used','Used'), ('Discarded','Discarded'))

    lab_order = models.ForeignKey(LabOrder, on_delete=models.CASCADE, related_name='samples')
    type = models.CharField(max_length=100, blank=True)
    collected_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=11, choices=STATUS_CHOICES, default='Collected')
    notes  = models.TextField(blank=True)

    def __str__(self):
        return f"Muestra #{self.id} · {self.type}"

    class Meta:
        db_table = 'samples'
        verbose_name = 'muestra'
        verbose_name_plural = 'muestras'


class Payment(models.Model):
    METHOD_CHOICES = (('Cash','Cash'), ('Card','Card'), ('Transfer','Transfer'), ('Insurance','Insurance'))
    STATUS_CHOICES = (('Pending','Pending'), ('Completed','Completed'), ('Rejected','Rejected'))

    lab_order = models.ForeignKey(LabOrder, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    payment_method = models.CharField(max_length=9, choices=METHOD_CHOICES, null=True, blank=True)
    status = models.CharField(max_length=9, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"Pago {self.amount} · Orden #{self.lab_order_id}"

    class Meta:
        db_table = 'payments'
        verbose_name = 'pago'
        verbose_name_plural = 'pagos'
