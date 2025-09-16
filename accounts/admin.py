from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Store


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('email', 'username', 'first_name', 'last_name', 'is_seller', 'is_staff')
    list_filter = ('is_seller', 'is_staff', 'is_superuser', 'is_active', 'date_joined')
    search_fields = ('email', 'username', 'first_name', 'last_name')
    ordering = ('email',)
    
    fieldsets = UserAdmin.fieldsets + (
        ('Información adicional', {'fields': ('phone', 'address', 'is_seller')}),
    )


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'owner__email', 'owner__username')
    readonly_fields = ('created_at',)
