from django.db import models

# Create your models here.
from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class Categoria(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="categorias",
    )

    nome = models.CharField(max_length=100)

    limite = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(Decimal("0.00"))],
    )

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Gasto(models.Model):
    TIPOS = [
        ("despesa", "Despesa"),
        ("receita", "Receita"),
    ]
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="gastos",
        
    )
    tipo = models.CharField(
        max_length=10,
        choices=TIPOS,
        default="despesa",
    )

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="gastos",
    )

    valor = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )

    data = models.DateField()

    descricao = models.CharField(max_length=255)

    class Meta:
        ordering = ["-data", "-id"]

    def __str__(self):
        return f"{self.descricao} — {self.valor}"