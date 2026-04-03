from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Linea, Ubicacion

@receiver(post_save, sender=Linea)
def crear_ubicaciones_linea(sender, instance, created, **kwargs):
    if created:
        columnas = ['A','B','C','D','E','F']

        for col in columnas:
            for pos in range(1, 6):
                Ubicacion.objects.create(
                    linea=instance,
                    columna=col,
                    posicion=pos
                )
    def __str__(self):
        return f"{self.columna}{self.posicion}"