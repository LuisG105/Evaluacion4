from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Alumno(models.Model):
    rut = models.CharField(max_length=12, unique=True)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    carrera = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.rut} - {self.nombres} {self.apellidos}"

class AsignaturaSemestre(models.Model):
    codigo = models.CharField(max_length=10)
    nombre = models.CharField(max_length=100)
    semestre = models.CharField(max_length=6)
    nota_final = models.DecimalField(
        max_digits=2,
        decimal_places=1,
        validators=[MinValueValidator(4.0), MaxValueValidator(7.0)]
    )
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['alumno', 'codigo'], name='unique_alumno_codigo')
        ]

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


#Datos para entrar y no olvidarme
#Admin
#lg035540@gmail.com
#Luis1234