import django.core.validators
import django.db.models.deletion
from django.db import migrations, models
from django.db.models import Q


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Edition",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("year", models.PositiveSmallIntegerField(unique=True, verbose_name="ano")),
                ("title", models.CharField(blank=True, max_length=120, verbose_name="título")),
                ("is_published", models.BooleanField(default=False, verbose_name="publicada")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="criada em")),
            ],
            options={"verbose_name": "edição", "verbose_name_plural": "edições", "ordering": ["-year"]},
        ),
        migrations.CreateModel(
            name="Category",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, verbose_name="nome")),
                ("kind", models.CharField(choices=[("best", "Melhores"), ("worst", "Piores")], default="best", max_length=8, verbose_name="tipo")),
                ("position", models.PositiveSmallIntegerField(default=1, validators=[django.core.validators.MinValueValidator(1)], verbose_name="ordem")),
                ("edition", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="categories", to="awards.edition", verbose_name="edição")),
            ],
            options={"verbose_name": "categoria", "verbose_name_plural": "categorias", "ordering": ["position", "name"]},
        ),
        migrations.CreateModel(
            name="Nominee",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=180, verbose_name="nome")),
                ("subtitle", models.CharField(blank=True, max_length=180, verbose_name="subtítulo / autor")),
                ("description", models.TextField(blank=True, verbose_name="descrição")),
                ("image", models.ImageField(blank=True, upload_to="nominees/%Y/", verbose_name="imagem de fundo")),
                ("entry_type", models.CharField(choices=[("nominee", "Indicado"), ("honorable", "Menção honrosa")], default="nominee", max_length=12, verbose_name="tipo de entrada")),
                ("position", models.PositiveSmallIntegerField(default=1, validators=[django.core.validators.MinValueValidator(1)], verbose_name="ordem")),
                ("is_winner", models.BooleanField(default=False, verbose_name="vencedor")),
                ("category", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="entries", to="awards.category", verbose_name="categoria")),
            ],
            options={"verbose_name": "indicado / menção honrosa", "verbose_name_plural": "indicados e menções honrosas", "ordering": ["entry_type", "position", "name"]},
        ),
        migrations.AddConstraint(model_name="category", constraint=models.UniqueConstraint(fields=("edition", "name"), name="unique_category_name_per_edition")),
        migrations.AddConstraint(model_name="category", constraint=models.UniqueConstraint(fields=("edition", "position"), name="unique_category_position_per_edition")),
        migrations.AddConstraint(model_name="nominee", constraint=models.UniqueConstraint(condition=Q(entry_type="nominee"), fields=("category", "position"), name="unique_nominee_position_per_category")),
        migrations.AddConstraint(model_name="nominee", constraint=models.UniqueConstraint(condition=Q(entry_type="honorable"), fields=("category", "position"), name="unique_honorable_position_per_category")),
        migrations.AddConstraint(model_name="nominee", constraint=models.UniqueConstraint(condition=Q(is_winner=True), fields=("category",), name="one_winner_per_category")),
        migrations.AddConstraint(model_name="nominee", constraint=models.CheckConstraint(condition=Q(position__lte=5) | Q(entry_type="honorable"), name="nominee_position_max_five")),
    ]
