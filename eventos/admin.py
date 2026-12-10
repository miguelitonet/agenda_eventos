from django.contrib import admin

from .models import Categoria, Evento, Ubicacion
# Register your models here.
admin.site.register(Categoria)
@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ["titulo", "categoria", "fecha_inicio", "lugar", "cupo", "publicado"]
    list_filter = ["publicado", "categoria"]
    search_fields = ["titulo", "lugar"]
    date_hierarchy = "fecha_inicio"
    list_editable = ["publicado"]
    list_select_related = ["categoria"]
admin.site.register(Ubicacion)