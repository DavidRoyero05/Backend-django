from django.contrib import admin
from django.db import models as djm
from .models import Panel, Test, Parameter, PanelTest

# ---- Admin base inteligente (evita errores si cambian nombres de campos) ----
class SmartAdmin(admin.ModelAdmin):
    TEXT = ('name', 'first_name', 'last_name', 'full_name', 'title',
            'code', 'email', 'document', 'document_number')
    DATES = ('created_at', 'created_on', 'date', 'updated_at', 'updated_on')
    FLAGS = ('status', 'state', 'is_active', 'active', 'enabled')

    def _fields(self):
        return {f.name for f in self.model._meta.get_fields() if isinstance(f, djm.Field)}

    def get_list_display(self, request):
        names = self._fields()
        picks = [c for c in ('id', 'code', 'name', 'first_name', 'last_name') if c in names]
        for c in self.DATES:
            if c in names:
                picks.append(c)
                break
        if not picks:
            picks = [next(iter(names))] if names else ['id']
        return tuple(picks[:4])

    def get_list_filter(self, request):
        names = self._fields()
        for c in self.FLAGS:
            if c in names:
                return (c,)
        return ()

    def get_search_fields(self, request):
        names = self._fields()
        return tuple(c for c in self.TEXT if c in names)

@admin.register(Panel)
class PanelAdmin(SmartAdmin): pass

@admin.register(Test)
class TestAdmin(SmartAdmin): pass

@admin.register(Parameter)
class ParameterAdmin(SmartAdmin): pass

@admin.register(PanelTest)
class PanelTestAdmin(SmartAdmin): pass

