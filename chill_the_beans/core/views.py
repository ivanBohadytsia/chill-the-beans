from django.shortcuts import render
from .models import MenuCategory, MenuItem, Location, SiteSettings


def shared_context():
    return {'site_settings': SiteSettings.objects.first()}


def home(request):
    context = shared_context()
    context['featured_items'] = MenuItem.objects.filter(is_available=True, is_featured=True).select_related('category')[:3]
    context['locations_preview'] = Location.objects.filter(is_active=True)[:3]
    return render(request, 'core/home.html', context)


def menu(request):
    context = shared_context()
    context['categories'] = MenuCategory.objects.prefetch_related('items').all()
    context['coffee_items'] = [
        ('Tea', '€2.00'), ('Americano', '€3.40'), ('Espresso', '€2.90'),
        ('Latte', '€3.90'), ('Cappuccino', '€3.90'), ('Flat White', '€3.60'),
        ('Iced Latte', '€4.30'), ('Mocha', '€4.00'), ('Dirty Chai', '€4.00'),
        ('Chai', '€3.90'), ('Hot Chocolate', '€3.90'), ('Kids Hot Chocolate', '€2.90'),
        ('Matcha', '€3.90'), ('Strawberry / Blueberry', '€4.80'),
        ('Iced Americano', '€3.90'), ('Iced Mocha', '€4.40'), ('Cold Foam', '€0.50'),
    ]
    context['sandwich_items'] = [
        ('The Ham & Cheese', '€8.50'), ('The Chicken & Chorizo', '€8.50'), ('The Beef', '€8.50'),
    ]
    return render(request, 'core/menu.html', context)


def locations(request):
    context = shared_context()
    context['locations'] = Location.objects.filter(is_active=True)
    context['fallback_locations'] = ['Castletroy Store', 'Mungret Store', 'Ennis Road Store', 'Kilmallock Store']
    return render(request, 'core/locations.html', context)


def about(request):
    return render(request, 'core/about.html', shared_context())


def contact(request):
    return render(request, 'core/contact.html', shared_context())
