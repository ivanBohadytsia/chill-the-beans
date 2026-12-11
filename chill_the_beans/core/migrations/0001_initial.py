# Generated for the Chill The Beans starter project.
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='MenuCategory', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('name', models.CharField(max_length=80, unique=True)),
            ('slug', models.SlugField(unique=True)),
            ('sort_order', models.PositiveIntegerField(default=0)),
        ], options={'ordering': ['sort_order', 'name'], 'verbose_name_plural': 'menu categories'}),
        migrations.CreateModel(name='Location', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('name', models.CharField(max_length=100)),
            ('address', models.CharField(blank=True, max_length=255)),
            ('hours', models.TextField(blank=True, help_text='Add opening hours when confirmed.')),
            ('phone', models.CharField(blank=True, max_length=40)),
            ('map_url', models.URLField(blank=True, help_text='Paste the Google Maps directions link.')),
            ('photo', models.ImageField(blank=True, null=True, upload_to='locations/')),
            ('is_active', models.BooleanField(default=True)),
            ('sort_order', models.PositiveIntegerField(default=0)),
        ], options={'ordering': ['sort_order', 'name']}),
        migrations.CreateModel(name='SiteSettings', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('brand_story', models.TextField(blank=True)),
            ('email', models.EmailField(blank=True, max_length=254)),
            ('phone', models.CharField(blank=True, max_length=40)),
            ('instagram_url', models.URLField(blank=True)),
            ('facebook_url', models.URLField(blank=True)),
        ]),
        migrations.CreateModel(name='MenuItem', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('name', models.CharField(max_length=120)),
            ('description', models.TextField(blank=True)),
            ('price', models.DecimalField(blank=True, decimal_places=2, max_digits=6, null=True)),
            ('photo', models.ImageField(blank=True, null=True, upload_to='menu/')),
            ('is_featured', models.BooleanField(default=False)),
            ('is_available', models.BooleanField(default=True)),
            ('sort_order', models.PositiveIntegerField(default=0)),
            ('category', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='core.menucategory')),
        ], options={'ordering': ['sort_order', 'name']}),
    ]
