# cafe/views.py
from django.shortcuts import render, redirect
from .forms import OrderForm
from .models import LightFood, HeavyFood, Chapati, Drink
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def home(request):
    return render(request, 'home.html')

def order_view(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            # Corrected field names to match the updated form
            request.session['light_food_ids'] = list(form.cleaned_data['light_food'].values_list('id', flat=True))
            request.session['heavy_food_ids'] = list(form.cleaned_data['heavy_food'].values_list('id', flat=True))
            request.session['chapati_ids'] = list(form.cleaned_data['chapati'].values_list('id', flat=True))
            request.session['drink_ids'] = list(form.cleaned_data['drink'].values_list('id', flat=True))  # Corrected here
            return redirect('confirm_order')
    else:
        form = OrderForm()
    return render(request, 'order.html', {'form': form})

def confirm_order(request):
  
    light_food_items = LightFood.objects.filter(id__in=request.session.get('light_food_ids', []))
    heavy_food_items = HeavyFood.objects.filter(id__in=request.session.get('heavy_food_ids', []))
    chapati_items = Chapati.objects.filter(id__in=request.session.get('chapati_ids', []))
    drink_items = Drink.objects.filter(id__in=request.session.get('drink_ids', []))

    all_items = list(light_food_items) + list(heavy_food_items) + list(chapati_items) + list(drink_items)
    total_price = sum(item.price for item in all_items)

    if request.method == 'POST':
        # Order placed logic here
        request.session.flush()
        return render(request, 'succes.html')

    return render(request, 'confirm_order.html', {
        'items': all_items,
        'total': total_price
    })
