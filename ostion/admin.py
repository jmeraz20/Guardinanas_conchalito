from django.contrib import admin
from .models import *

admin.site.register(Granja)
admin.site.register(Seccion)
admin.site.register(Linea)
@admin.register(Costal)
class CostalAdmin(admin.ModelAdmin):
    list_display = ('id', 'codigo', 'estado', 'clasificacion', 'fecha_creacion')
    list_filter = ('estado', 'clasificacion')
    search_fields = ('id',)
admin.site.register(Lote)
admin.site.register(DistribucionLote)
admin.site.register(Medicion)
admin.site.register(MovimientoCostal)
admin.site.register(Ubicacion)
