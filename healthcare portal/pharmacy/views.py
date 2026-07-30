from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Category, Medicine, StockMovement, Dispensing
from .forms import CategoryForm, MedicineForm, StockForm, DispenseForm


@login_required
def pharmacy_dashboard(request):
    total_medicines = Medicine.objects.count()
    total_categories = Category.objects.count()
    low_stock_medicines = Medicine.objects.filter(stock_quantity__lt=10, is_active=True)
    recent_dispensings = Dispensing.objects.order_by('-dispensing_date')[:5]
    
    context = {
        'total_medicines': total_medicines,
        'total_categories': total_categories,
        'low_stock_medicines': low_stock_medicines,
        'recent_dispensings': recent_dispensings,
    }
    return render(request, 'pharmacy/pharmacy_dashboard.html', context)


@login_required
def medicine_list(request):
    medicines = Medicine.objects.select_related('category').all()
    return render(request, 'pharmacy/medicine_list.html', {'medicines': medicines})


@login_required
def medicine_detail(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    return render(request, 'pharmacy/medicine_detail.html', {'medicine': medicine})


@login_required
def medicine_create(request):
    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Medicine created successfully!')
            return redirect('medicine_list')
    else:
        form = MedicineForm()
    return render(request, 'pharmacy/medicine_form.html', {'form': form})


@login_required
def medicine_update(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=medicine)
        if form.is_valid():
            form.save()
            messages.success(request, 'Medicine updated successfully!')
            return redirect('medicine_detail', pk=medicine.pk)
    else:
        form = MedicineForm(instance=medicine)
    return render(request, 'pharmacy/medicine_form.html', {'form': form})


@login_required
def medicine_delete(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    if request.method == 'POST':
        medicine.delete()
        messages.success(request, 'Medicine deleted successfully!')
        return redirect('medicine_list')
    return render(request, 'pharmacy/medicine_confirm_delete.html', {'medicine': medicine})


@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'pharmacy/category_list.html', {'categories': categories})


@login_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category created successfully!')
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'pharmacy/category_form.html', {'form': form})


@login_required
def stock_create(request):
    if request.method == 'POST':
        form = StockForm(request.POST)
        if form.is_valid():
            stock_movement = form.save()
            medicine = stock_movement.medicine
            if stock_movement.movement_type == 'IN':
                medicine.stock_quantity += stock_movement.quantity
            else:
                medicine.stock_quantity -= stock_movement.quantity
            medicine.save()
            messages.success(request, 'Stock updated successfully!')
            return redirect('medicine_list')
    else:
        form = StockForm()
    return render(request, 'pharmacy/stock_form.html', {'form': form})


@login_required
def dispensing_list(request):
    dispensings = Dispensing.objects.select_related('medicine').all()
    return render(request, 'pharmacy/dispensing_list.html', {'dispensings': dispensings})


@login_required
def dispense_create(request):
    if request.method == 'POST':
        form = DispenseForm(request.POST)
        if form.is_valid():
            dispensing = form.save()
            medicine = dispensing.medicine
            if medicine.stock_quantity >= dispensing.quantity:
                medicine.stock_quantity -= dispensing.quantity
                medicine.save()
                messages.success(request, 'Medicine dispensed successfully!')
                return redirect('dispensing_list')
            else:
                messages.error(request, 'Insufficient stock!')
    else:
        form = DispenseForm()
    return render(request, 'pharmacy/dispense_form.html', {'form': form})
