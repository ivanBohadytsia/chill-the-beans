from decimal import Decimal
from django.db import migrations

def add_initial_content(apps, schema_editor):
    Category = apps.get_model('core', 'MenuCategory')
    Item = apps.get_model('core', 'MenuItem')
    Location = apps.get_model('core', 'Location')
    categories = {}
    for index, name in enumerate(['Coffee', 'Tea & Other Drinks', 'Sandwiches', 'Extras']):
        categories[name] = Category.objects.create(name=name, slug=name.lower().replace(' & ', '-').replace(' ', '-'), sort_order=index)
    coffee = [
        ('Tea', '2.00'), ('Americano', '3.40'), ('Espresso', '2.90'), ('Latte', '3.90'),
        ('Cappuccino', '3.90'), ('Flat White', '3.60'), ('Iced Latte', '4.30'), ('Mocha', '4.00'),
        ('Dirty Chai', '4.00'), ('Chai', '3.90'), ('Hot Chocolate', '3.90'),
        ('Kids Hot Chocolate', '2.90'), ('Matcha', '3.90'), ('Strawberry / Blueberry', '4.80'),
        ('Iced Americano', '3.90'), ('Iced Mocha', '4.40'), ('Cold Foam', '0.50'),
    ]
    for i, (name, price) in enumerate(coffee):
        target = categories['Coffee'] if name in ['Americano','Espresso','Latte','Cappuccino','Flat White','Iced Latte','Mocha','Dirty Chai','Iced Americano','Iced Mocha','Cold Foam'] else categories['Tea & Other Drinks']
        Item.objects.create(category=target, name=name, price=Decimal(price), sort_order=i)
    sandwiches = [
        ('The Ham & Cheese', 'Glazed ham, cheddar cheese, rocket & mayo served on toasted sourdough', '8.50'),
        ('The Chicken & Chorizo', 'Baked sliced chicken glazed with hot honey, chorizo, mozzarella & rocket on toasted sourdough', '8.50'),
        ('The Beef', 'Slow cooked Irish beef with chipotle mayo, cheddar cheese & rocket on a toasted ciabatta', '8.50'),
    ]
    for i, (name, description, price) in enumerate(sandwiches):
        Item.objects.create(category=categories['Sandwiches'], name=name, description=description, price=Decimal(price), sort_order=i)
    extras = [('Minerals','1.80'),('Snack bar','1.00'),('Protein balls','2.00'),('Biscoff protein ball','3.00'),('Oats','4.00'),('Treats','3.60')]
    for i, (name, price) in enumerate(extras):
        Item.objects.create(category=categories['Extras'], name=name, price=Decimal(price), sort_order=i)
    stores = [
        ('Charleville Store', '54 Main St, Rathgoggan Middle, Charleville'),
        ('Castletroy Store', ''), ('Mungret Store', ''), ('Ennis Road Store', ''), ('Kilmallock Store', ''),
    ]
    for i, (name, address) in enumerate(stores):
        Location.objects.create(name=name, address=address, sort_order=i)

def remove_initial_content(apps, schema_editor):
    apps.get_model('core', 'Location').objects.all().delete()
    apps.get_model('core', 'MenuItem').objects.all().delete()
    apps.get_model('core', 'MenuCategory').objects.all().delete()

class Migration(migrations.Migration):
    dependencies = [('core', '0001_initial')]
    operations = [migrations.RunPython(add_initial_content, remove_initial_content)]
