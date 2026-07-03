from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User
from django.db import models
from datetime import date

# Create your models here.
class Weight(models.Model):

    def __str__(self):
        return f"{self.user.username} - {self.weight} kg"

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="weights",
    )

    weight = models.DecimalField(
        "Peso",
        max_digits=5,
        decimal_places=2,
        validators=[
            MinValueValidator(20),
            MaxValueValidator(400),
        ]
    )
    
    date = models.DateField(
        "Data",
        )

    notes = models.TextField(
        "Notas",
        blank=True,
        null=True
    )

    @property
    def bmi(self):

        height = self.user.profile.height / 100

        return round(
            self.weight / (height ** 2),
            2
        )

        # Weight.bmi

        class Meta:
            ordering = ["-date"]

class BodyMeasurement(models.Model):

    def __str__(self):
        return f"{self.user.username} - {self.date}"

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="bodyMeasurements",
    )
    date = models.DateField(
        "Data",
    )

    neck = models.DecimalField(
        "Pescoço",
        max_digits=5,
        decimal_places=2
    )

    chest = models.DecimalField(
        "Peito",
        max_digits=5,
        decimal_places=2
    )

    waist = models.DecimalField(
        "Cintura",
        max_digits=5,
        decimal_places=2
    )

    abdomen = models.DecimalField(
        "Abdomen",
        max_digits=5,
        decimal_places=2
    )

    hip = models.DecimalField(
        "Quadril",
        max_digits=5,
        decimal_places=2
    )

    left_arm = models.DecimalField(
        "Braço Esquerdo",
        max_digits=5,
        decimal_places=2
    )

    right_arm = models.DecimalField(
        "Braço Direito",
        max_digits=5,
        decimal_places=2
    )

    left_forearm = models.DecimalField(
        "Antebraço Esquerdo",
        max_digits=5,
        decimal_places=2
    )

    right_forearm = models.DecimalField(
        "Antebraço Direito",
        max_digits=5,
        decimal_places=2
    )

    left_thigh = models.DecimalField(
        "Coxa Esquerda",
        max_digits=5,
        decimal_places=2
    )

    right_thigh = models.DecimalField(
        "Coxa Direita",
        max_digits=5,
        decimal_places=2
    )

    left_calf = models.DecimalField(
        "Panturrilha Esquerda",
        max_digits=5,
        decimal_places=2
    )

    right_calf = models.DecimalField(
        "Panturrilha Direita",
        max_digits=5,
        decimal_places=2
    )

    class Meta:
        ordering = ["-date"]
