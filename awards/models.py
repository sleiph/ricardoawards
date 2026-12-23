from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Q
from django.urls import reverse


class Edition(models.Model):
    year = models.PositiveSmallIntegerField("ano", unique=True)
    title = models.CharField("título", max_length=120, blank=True)
    is_published = models.BooleanField("publicada", default=False)
    created_at = models.DateTimeField("criada em", auto_now_add=True)

    class Meta:
        ordering = ["-year"]
        verbose_name = "edição"
        verbose_name_plural = "edições"

    def __str__(self):
        return self.title or f"Ricardo Awards {self.year}"

    def get_absolute_url(self):
        return reverse("edition", args=[self.year])


class Category(models.Model):
    class Kind(models.TextChoices):
        BEST = "best", "Melhores"
        WORST = "worst", "Piores"

    edition = models.ForeignKey(Edition, on_delete=models.CASCADE, related_name="categories", verbose_name="edição")
    name = models.CharField("nome", max_length=120)
    kind = models.CharField("tipo", max_length=8, choices=Kind.choices, default=Kind.BEST)
    position = models.PositiveSmallIntegerField("ordem", default=1, validators=[MinValueValidator(1)])

    class Meta:
        ordering = ["position", "name"]
        verbose_name = "categoria"
        verbose_name_plural = "categorias"
        constraints = [
            models.UniqueConstraint(fields=["edition", "name"], name="unique_category_name_per_edition"),
            models.UniqueConstraint(fields=["edition", "position"], name="unique_category_position_per_edition"),
        ]

    def __str__(self):
        return f"{self.edition.year} · {self.name}"


class Nominee(models.Model):
    class EntryType(models.TextChoices):
        NOMINEE = "nominee", "Indicado"
        HONORABLE = "honorable", "Menção honrosa"
        LEFT_RANKING = "left_ranking", "Saiu do ranking"

    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="entries", verbose_name="categoria")
    name = models.CharField("nome", max_length=180)
    subtitle = models.CharField("subtítulo / autor", max_length=180, blank=True)
    description = models.TextField("descrição", blank=True)
    image = models.ImageField("imagem de fundo", upload_to="nominees/%Y/", blank=True)
    entry_type = models.CharField("tipo de entrada", max_length=12, choices=EntryType.choices, default=EntryType.NOMINEE)
    position = models.PositiveSmallIntegerField("ordem", default=1, validators=[MinValueValidator(1)])
    is_winner = models.BooleanField("vencedor", default=False)
    added_at = models.DateField("data em que foi adicionado", blank=True, null=True)
    left_ranking_at = models.DateField("data em que saiu do ranking", blank=True, null=True)

    class Meta:
        ordering = ["entry_type", "position", "name"]
        verbose_name = "indicado / menção honrosa"
        verbose_name_plural = "indicados e menções honrosas"
        constraints = [
            models.UniqueConstraint(
                fields=["category", "position"],
                condition=Q(entry_type="nominee"),
                name="unique_nominee_position_per_category",
            ),
            models.UniqueConstraint(
                fields=["category", "position"],
                condition=Q(entry_type="honorable"),
                name="unique_honorable_position_per_category",
            ),
            models.UniqueConstraint(
                fields=["category"],
                condition=Q(is_winner=True),
                name="one_winner_per_category",
            ),
            models.CheckConstraint(
                condition=Q(position__lte=5) | ~Q(entry_type="nominee"),
                name="nominee_position_max_five",
            ),
        ]

    def clean(self):
        super().clean()
        if self.is_winner and self.entry_type != self.EntryType.NOMINEE:
            raise ValidationError({"is_winner": "Só um indicado pode ser marcado como vencedor."})
        if self.entry_type == self.EntryType.NOMINEE and self.position > 5:
            raise ValidationError({"position": "Uma categoria pode ter até cinco indicados."})
        if self.pk and self.entry_type == self.EntryType.NOMINEE:
            duplicate = Nominee.objects.filter(category=self.category, entry_type=self.EntryType.NOMINEE).exclude(pk=self.pk).count()
            if duplicate >= 5:
                raise ValidationError("Uma categoria pode ter até cinco indicados.")

    def __str__(self):
        return self.name
