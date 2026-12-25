from django.db import migrations

RENAMES = {
    'tomato': 'plum',
    'yellow': 'indigo',
    'green': 'teal',
    'sky': 'ocean',
    'pink': 'violet',
    'night': 'midnight',
}


def to_night(apps, schema_editor):
    Game = apps.get_model('games', 'Game')
    for old, new in RENAMES.items():
        Game.objects.filter(colour=old).update(colour=new)


def to_bright(apps, schema_editor):
    Game = apps.get_model('games', 'Game')
    for old, new in RENAMES.items():
        Game.objects.filter(colour=new).update(colour=old)


class Migration(migrations.Migration):
    dependencies = [('games', '0002_night_colours')]
    operations = [migrations.RunPython(to_night, to_bright)]
