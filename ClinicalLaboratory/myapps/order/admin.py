from django.contrib import admin
from django.contrib.admin import SimpleListFilter
from .models import LabOrder, LabOrderTest, Sample, Payment

# ------------------ utilidades ------------------
def get_attr(obj, candidates, default='-'):
    """Devuelve el primer atributo existente en 'candidates'."""
    for name in candidates:
        if hasattr(obj, name):
            return getattr(obj, name)
    return default

def first_field_name(model, candidates):
    """Devuelve el primer nombre de campo que exista en el modelo."""
    names = {f.name for f in model._meta.get_fields()}
    for c in candidates:
        if c in names:
            return c
    return None

# ------------------ filtro inteligente ------------------
class StatusSmartFilter(SimpleListFilter):
    title = 'Status'
    parameter_name = 'status'   # nombre de la querystring

    CANDIDATES = ('status', 'state')

    def _field(self, model):
        return first_field_name(model, self.CANDIDATES)

    def lookups(self, request, model_admin):
        field = self._field(model_admin.model)
        if not field:
            return []
        qs = (model_admin.model.objects
              .order_by()
              .values_list(field, flat=True)
              .distinct())
        return [(str(v), str(v)) for v in qs if v is not None]

    def queryset(self, request, queryset):
        field = self._field(queryset.model)
        val = self.value()
        if not field or val is None:
            return queryset
        # intenta castear booleanos/enteros si aplica
        if val in ('True', 'False'):
            val = (val == 'True')
        try:
            return queryset.filter(**{field: val})
        except Exception:
            try:
                return queryset.filter(**{field: int(val)})
            except Exception:
                return queryset.filter(**{field: val})

# ------------------ Inlines ------------------
class LabOrderTestInline(admin.TabularInline):
    model = LabOrderTest
    extra = 0

class SampleInline(admin.TabularInline):
    model = Sample
    extra = 0

class PaymentInline(admin.TabularInline):
    model = Payment
    extra = 0

# ------------------ Admins ------------------
@admin.register(LabOrder)
class LabOrderAdmin(admin.ModelAdmin):
    inlines = [LabOrderTestInline, SampleInline, PaymentInline]

    def created_display(self, obj):
        return get_attr(obj, ('created_at', 'created_on', 'created', 'order_date', 'date'))

    def status_display(self, obj):
        return get_attr(obj, ('status', 'state'))

    created_display.short_description = 'Created'
    status_display.short_description = 'Status'

    list_display = ('id', 'created_display', 'status_display')
    list_filter = (StatusSmartFilter,)   # ✅ ahora sí válido
    search_fields = ('id',)

@admin.register(LabOrderTest)
class LabOrderTestAdmin(admin.ModelAdmin):
    def order_display(self, obj):
        return get_attr(obj, ('laborder', 'order', 'lab_order'))
    def test_display(self, obj):
        return get_attr(obj, ('test',))
    order_display.short_description = 'Order'
    test_display.short_description = 'Test'
    list_display = ('id', 'order_display', 'test_display')
    search_fields = ('id',)

@admin.register(Sample)
class SampleAdmin(admin.ModelAdmin):
    def order_display(self, obj):
        return get_attr(obj, ('laborder', 'order', 'lab_order'))
    def taken_display(self, obj):
        return get_attr(obj, ('taken_at', 'collected_at', 'sample_date', 'date_taken', 'date'))
    order_display.short_description = 'Order'
    taken_display.short_description = 'Taken at'
    list_display = ('id', 'order_display', 'taken_display')
    search_fields = ('id',)

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    def order_display(self, obj):
        return get_attr(obj, ('laborder', 'order', 'lab_order'))
    def amount_display(self, obj):
        return get_attr(obj, ('amount', 'total', 'value', 'price'))
    order_display.short_description = 'Order'
    amount_display.short_description = 'Amount'
    list_display = ('id', 'order_display', 'amount_display')
    search_fields = ('id',)
