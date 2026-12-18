from django.db import migrations


DEFAULT_ITEM_TYPES = [
    'Starter',
    'Main Course',
    'Snacks',
    'Beverage',
    'Dessert',
]


def seed_item_types(apps, schema_editor):
    ItemType = apps.get_model('Items', 'ItemType')
    for type_name in DEFAULT_ITEM_TYPES:
        ItemType.objects.get_or_create(type_name=type_name)


def remove_item_types(apps, schema_editor):
    ItemType = apps.get_model('Items', 'ItemType')
    ItemType.objects.filter(type_name__in=DEFAULT_ITEM_TYPES).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('Items', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_item_types, remove_item_types),
    ]
