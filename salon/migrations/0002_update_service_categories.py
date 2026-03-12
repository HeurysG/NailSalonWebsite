from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('salon', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='service',
            name='category',
            field=models.CharField(choices=[('natural_nails', 'Natural Nails'), ('nail_enhancements', 'Nail Enhancements'), ('kids_services', 'Kids Services 12 and Under')], max_length=20),
        ),
    ]

