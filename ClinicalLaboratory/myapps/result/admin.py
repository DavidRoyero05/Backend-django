from django.contrib import admin
from django.db import models as djm
from .models import Result

class SmartAdmin(admin.ModelAdmin):
    TEXT = ('name','code','test','patient','doctor','notes','comment','method')
    DATES = ('created_at','result_date','date','updated_at')
    FLAGS = ('status','state','is_valid','approved')

    def _fields(self):
        return {f.name for f in self.model._meta.get_fields() if isinstance(f, djm.Field)}

    def get_list_display(self, request):
        names = self._fields()
        picks = [c for c in ('id','code','test','patient','name') if c in names]
        for c in self.DATES:
            if c in names:
                picks.append(c); break
        if not picks:
            picks = [next(iter(names))] if names else ['id']
        return tuple(picks[:5])

    def get_list_filter(self, request):
        names = self._fields()
        for c in self.FLAGS:
            if c in names:
                return (c,)
        return ()

    def get_search_fields(self, request):
        names = self._fields()
        return tuple(c for c in self.TEXT if c in names)

@admin.register(Result)
class ResultAdmin(SmartAdmin):
    pass
