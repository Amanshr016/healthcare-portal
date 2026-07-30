from django.contrib import admin
from .models import Category, Medicine, StockMovement, Dispensing

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name']

@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ['name', 'generic_name', 'category', 'price', 'stock_quantity', 'is_active', 'created_at']
    list_filter = ['category', 'is_active', 'requires_prescription']
    search_fields = ['name', 'generic_name', 'manufacturer']

@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ['medicine', 'quantity', 'movement_type', 'date']
    list_filter = ['movement_type']

@admin.register(Dispensing)
class DispensingAdmin(admin.ModelAdmin):
    list_display = ['medicine', 'patient_name', 'quantity', 'dispensing_date']
    search_fields = ['medicine__name', 'patient_name']
