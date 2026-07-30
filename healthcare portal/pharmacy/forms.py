from django import forms
from .models import Category, Medicine, StockMovement, Dispensing


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']


class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = ['name', 'generic_name', 'category', 'description', 'price', 
                  'stock_quantity', 'manufacturer', 'expiry_date', 
                  'requires_prescription', 'is_active']
        widgets = {
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class StockForm(forms.ModelForm):
    class Meta:
        model = StockMovement
        fields = ['medicine', 'quantity', 'movement_type', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3}),
        }


class DispenseForm(forms.ModelForm):
    class Meta:
        model = Dispensing
        fields = ['medicine', 'patient_name', 'quantity', 'prescribed_by', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3}),
        }
