from django.db import models

# Lote de ostión
class Lote(models.Model):
    nombre_lote= models.CharField(max_length=150)
    proveedor = models.CharField(max_length=100)
    especie = models.CharField(max_length=50)
    cantidad = models.IntegerField()
    fecha_ingreso = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Lote {self.id} - {self.nombre_lote}"

# Granja
class Granja(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre
    
# Sección       
class Seccion(models.Model):
    granja = models.ForeignKey(Granja, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50)  # Sección 1, 2, etc

    def __str__(self):
        return self.nombre
    
# Línea de la granja
class Linea(models.Model):
    seccion = models.ForeignKey(Seccion, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=10)  # L1, L2

    def __str__(self):
        return f"{self.seccion} - {self.nombre}"


    
# Costal de ostión
class Costal(models.Model):
    codigo = models.CharField(max_length=50, null=True, blank=True)
    estado = models.CharField(max_length=20, default='disponible')
    # disponible, ocupado, en_proceso, listo

    clasificacion = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )
    # chico, mediano, grande

    fecha_creacion = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Costal {self.id}"
    
class DistribucionLote(models.Model):
    lote = models.ForeignKey(Lote, on_delete=models.CASCADE)
    costal = models.ForeignKey(Costal, on_delete=models.CASCADE)
    codigo_costal= models.CharField(max_length=100)

    cantidad_semilla = models.IntegerField()
    tamaño_inicial = models.FloatField()

    fecha_asignacion = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Lote {self.lote.id} → Costal {self.costal.id}"

# Mediciones de un costal
class Medicion(models.Model):
    DistribucionLote = models.ForeignKey(DistribucionLote, on_delete=models.CASCADE)
    tamaño = models.FloatField()  # tamaño promedio actual
    mortalidad = models.FloatField(default=0)  # porcentaje de mortalidad
    observaciones = models.TextField(blank=True)
    fecha = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Medición Costal {self.costal.id} - {self.fecha}"
    
# Movimientos de un costal a otro
class MovimientoCostal(models.Model):
    costal_origen = models.ForeignKey(Costal, on_delete=models.CASCADE, related_name='origen')
    costal_destino = models.ForeignKey(Costal, on_delete=models.CASCADE, related_name='destino')

    cantidad_movida = models.IntegerField()

    motivo = models.CharField(max_length=50)
    # ejemplo: clasificacion, limpieza, redistribucion

    fecha = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.costal_origen} → {self.costal_destino}"
    
class Ubicacion(models.Model):
    linea  = models.ForeignKey(Linea, on_delete=models.CASCADE)
    
    columna = models.CharField(max_length=1)  # A–F
    posicion = models.IntegerField()  # 1–5

    costal = models.OneToOneField(
        DistribucionLote,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    ) 
    def __str__(self):
        return f"{self.linea} - {self.columna}{self.posicion}"