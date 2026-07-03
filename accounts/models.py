from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from datetime import date

# Create your models here.

class Profile(models.Model):

    def __str__(self):
        return self.user.username

    SEX_CHOICES = [
        ("M", "Masculino"),
        ("F", "Feminino"),
    ]

    ACTIVITY_LEVELS = [
        ("SED", "Sedentário"),
        ("LIG", "Levemente ativo"),
        ("MOD", "Moderadamente ativo"),
        ("ALT", "Muito ativo"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
    )

    birth_date = models.DateField(
        "Data de nascimento",
        null=True,
        blank=True,
    )

    sex = models.CharField(
        "Sexo",
        max_length=1,
        choices=SEX_CHOICES,
        null=True,
        blank=True,
    )

    height = models.DecimalField(
        "Altura",
        max_digits=5,
        decimal_places=2,
        validators=[
            MinValueValidator(50),
            MaxValueValidator(300),
        ],
        null=True,
        blank=True,
    )

    activity_level = models.CharField(
        "Nível de Atividade",
        max_length=3,
        choices=ACTIVITY_LEVELS,
        blank=True,
        )

    created_at = models.DateTimeField("Criado em ", auto_now_add=True)

    updated_at = models.DateTimeField("Atualizado em ", auto_now=True)

    @property
    def age(self):

        today = date.today()

        age = today.year - self.birth_date.year

        if ( today.month, today.day ) < ( self.birth_date.year, self.birth_date.month ):
            age -= 1

        return age

        # profile.age

    @property
    def is_complete(self):
        required_fields = [
            self.birth_date,
            self.sex,
            self.height,
            self.activity_level,
        ]

        return all(field is not None and field != "" for field in required_fields)

