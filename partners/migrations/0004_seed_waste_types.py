from django.db import migrations


WASTE_TYPES = [
    ('Glass', 'Recyclables', 'Glass'),
    ('Metal', 'Recyclables', 'Metal'),
    ('Organic', 'Compostable', 'Organic'),
    ('Other', 'General waste', 'Other'),
    ('Paper', 'Recyclables', 'Paper'),
    ('Plastic', 'Recyclables', 'Plastic'),
]


def seed_waste_types(apps, schema_editor):
    WasteType = apps.get_model('partners', 'WasteType')
    for name, parent_category, model_label in WASTE_TYPES:
        WasteType.objects.update_or_create(
            model_label=model_label,
            defaults={'name': name, 'parent_category': parent_category},
        )


class Migration(migrations.Migration):
    dependencies = [('partners', '0003_alter_partnerwastecatalog_options_and_more')]

    operations = [migrations.RunPython(seed_waste_types, migrations.RunPython.noop)]
