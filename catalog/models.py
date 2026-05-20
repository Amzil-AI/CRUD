from django.db import models


class Resource(models.Model):
    """Modèle TP — site CRUD MVC (séquence 2 / projet expertise)."""

    name = models.CharField("Nom", max_length=120)
    category = models.CharField("Catégorie", max_length=80)
    quantity = models.PositiveIntegerField("Quantité", default=0)
    active = models.BooleanField("Actif", default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self) -> str:
        return f"{self.name} ({self.category})"
