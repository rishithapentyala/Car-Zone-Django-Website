from django.shortcuts import render,get_object_or_404
from .models import Car


def search(request):
    cars = Car.objects.all()

    # Fetch distinct countries and years from DB for filter dropdowns
    countries = Car.objects.values_list('country', flat=True).distinct().order_by('country')
    years = Car.objects.values_list('year', flat=True).distinct().order_by('year')

    # Get choices from model for condition, category, transmission
    condition_choices = dict(Car.CONDITION_CHOICES)
    category_choices = dict(Car.CATEGORY_CHOICES)
    transmission_choices = dict(Car.TRANSMISSION_CHOICES)

    # Filtering logic
    condition = request.GET.get('condition', '').strip()
    if condition:
        cars = cars.filter(condition__iexact=condition)

    country = request.GET.get('location', '').strip()
    if country:
        cars = cars.filter(country__iexact=country)

    year = request.GET.get('year', '').strip()
    if year.isdigit():
        cars = cars.filter(year=year)

    category = request.GET.get('category', '').strip()
    if category:
        cars = cars.filter(category__iexact=category)

    transmission = request.GET.get('transmission', '').strip()
    if transmission:
        cars = cars.filter(transmission__iexact=transmission)

    min_price = request.GET.get('min_price', '').strip()
    max_price = request.GET.get('max_price', '').strip()

    try:
        if min_price and max_price:
            min_p = float(min_price)
            max_p = float(max_price)
            if min_p <= max_p:
                cars = cars.filter(price__gte=min_p, price__lte=max_p)
            else:
                cars = cars.filter(price__gte=max_p, price__lte=min_p)
        elif min_price:
            min_p = float(min_price)
            cars = cars.filter(price__gte=min_p)
        elif max_price:
            max_p = float(max_price)
            cars = cars.filter(price__lte=max_p)
    except ValueError:
        pass

    context = {
        'cars': cars,
        'condition_choices': condition_choices,
        'category_choices': category_choices,
        'transmission_choices': transmission_choices,
        'countries': countries,
        'years': years,
    }

    return render(request, 'cars/cars.html', context)


def car_details(request, car_id):
    car = get_object_or_404(Car, pk=car_id)
    return render(request, 'cars/car_details.html', {'car': car})