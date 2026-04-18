from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('dashboard', '0004_storelocation'),
    ]

    operations = [
        migrations.RenameModel(
            old_name='TawkSettings',
            new_name='SmartsuppSettings',
        ),
        migrations.RemoveField(
            model_name='smartsuppsettings',
            name='widget_id',
        ),
        migrations.RemoveField(
            model_name='smartsuppsettings',
            name='property_id',
        ),
        migrations.AddField(
            model_name='smartsuppsettings',
            name='api_key',
            field=models.CharField(
                blank=True,
                max_length=255,
                help_text='Smartsupp API token (found in Smartsupp dashboard under Settings > Chat box > API key)',
            ),
        ),
        migrations.AlterModelOptions(
            name='smartsuppsettings',
            options={
                'verbose_name': 'Smartsupp Settings',
                'verbose_name_plural': 'Smartsupp Settings',
            },
        ),
    ]
