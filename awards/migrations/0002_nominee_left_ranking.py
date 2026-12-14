from django.db import migrations, models
from django.db.models import Q


class Migration(migrations.Migration):
    dependencies = [("awards", "0001_initial")]

    operations = [
        migrations.AddField(
            model_name="nominee",
            name="left_ranking_at",
            field=models.DateField(blank=True, null=True, verbose_name="data em que saiu do ranking"),
        ),
        migrations.AlterField(
            model_name="nominee",
            name="entry_type",
            field=models.CharField(
                choices=[
                    ("nominee", "Indicado"),
                    ("honorable", "Menção honrosa"),
                    ("left_ranking", "Saiu do ranking"),
                ],
                default="nominee",
                max_length=12,
                verbose_name="tipo de entrada",
            ),
        ),
        migrations.RemoveConstraint(
            model_name="nominee",
            name="nominee_position_max_five",
        ),
        migrations.AddConstraint(
            model_name="nominee",
            constraint=models.CheckConstraint(
                condition=Q(position__lte=5) | ~Q(entry_type="nominee"),
                name="nominee_position_max_five",
            ),
        ),
    ]
