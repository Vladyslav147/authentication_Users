from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser
from .forms import CustomUserCreationForm  # <--- Импортируем нашу форму регистрации

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    
    # Говорим админке использовать нашу форму для создания новых юзеров
    add_form = CustomUserCreationForm
    
    # 1. Настройка таблицы (список юзеров)
    list_display = ('email', 'first_name', 'last_name', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    search_fields = ('email', 'first_name', 'last_name')
    ordering = ('email',)

    # 2. Поля при РЕДАКТИРОВАНИИ (когда зашел в уже созданного)
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Личная информация', {'fields': ('first_name', 'last_name')}),
        ('Права доступа', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Важные даты', {'fields': ('last_login', 'date_joined')}),
    )

    # 3. Поля при СОЗДАНИИ (нажали кнопку "Добавить")
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            # Теперь тут будут поля как при регистрации на сайте!
            'fields': ('email', 'first_name', 'last_name', 'password1', 'password2'),
        }),
    )