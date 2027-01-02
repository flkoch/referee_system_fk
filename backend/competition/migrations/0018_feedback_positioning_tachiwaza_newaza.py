"""Rate the positioning in contest feedback standing and on the ground.

The positioning rated so far counts for Tachi-waza; Ne-waza starts unrated.
"""

import django.core.validators
from django.db import migrations
from django.db import models


def _rating(name):
    return models.PositiveSmallIntegerField(
        blank=True,
        null=True,
        validators=[django.core.validators.MaxValueValidator(4)],
        verbose_name=name,
    )


def _in_range(name):
    return models.CheckConstraint(
        condition=models.Q(
            (f"{name}__isnull", True), (f"{name}__lte", 4), _connector="OR"
        ),
        name=f"feedback_{name}_in_range",
    )


class Migration(migrations.Migration):
    dependencies = [
        ("competition", "0017_ranking_groups"),
    ]

    operations = [
        migrations.RemoveConstraint(
            model_name="contestfeedback",
            name="feedback_positioning_in_range",
        ),
        migrations.RenameField(
            model_name="contestfeedback",
            old_name="positioning",
            new_name="positioning_tachiwaza",
        ),
        migrations.AlterField(
            model_name="contestfeedback",
            name="positioning_tachiwaza",
            field=_rating("Positioning in Tachi-waza"),
        ),
        migrations.AddField(
            model_name="contestfeedback",
            name="positioning_newaza",
            field=_rating("Positioning in Ne-waza"),
        ),
        migrations.AddConstraint(
            model_name="contestfeedback",
            constraint=_in_range("positioning_tachiwaza"),
        ),
        migrations.AddConstraint(
            model_name="contestfeedback",
            constraint=_in_range("positioning_newaza"),
        ),
    ]
