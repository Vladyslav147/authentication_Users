from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model, authenticate

User = get_user_model()

# --- ФОРМА РЕГИСТРАЦИИ ---
class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        max_length=66,
        widget=forms.EmailInput(attrs={'class': 'input-register form-control', 'placeholder': 'Твой email'})
    )
    first_name = forms.CharField(
        required=True,
        max_length=50,
        widget=forms.TextInput(attrs={'class': 'input-register form-control', 'placeholder': 'Ваше имя'})
    )
    last_name = forms.CharField(
        required=True,
        max_length=50,
        widget=forms.TextInput(attrs={'class': 'input-register form-control', 'placeholder': 'Ваша фамилия'})
    )
    # Пароли Django подтянет сам из UserCreationForm, но мы добавим им стили
    
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email') # Только 3 поля + пароли

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Этот адрес электронной почты уже используется.')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = None # Убираем username, так как используем email
        if commit:
            user.save()
        return user
    

# --- ФОРМА ВХОДА ---
class CustomUserLoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Email',
        widget=forms.TextInput(attrs={'autofocus': True, 'class': 'input-register form-control', 'placeholder': 'Твой email'})
    )
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'class': 'input-register form-control', 'placeholder': 'Твой пароль'})
    )
    # Метод clean здесь стандартный, его можно упростить, но пока оставим как есть, он рабочий.


# --- ФОРМА РЕДАКТИРОВАНИЯ ПРОФИЛЯ ---
class CustomUserUpdateForm(forms.ModelForm):
    # Мы просто переопределяем виджеты, чтобы добавить CSS классы
    class Meta:
        model = User
        # ОСТАВИЛИ ТОЛЬКО БАЗУ:
        fields = ('first_name', 'last_name', 'email') 
        
        widgets = {
            'email': forms.EmailInput(attrs={'class': 'input-register form-control', 'placeholder': 'Твой email'}),
            'first_name': forms.TextInput(attrs={'class': 'input-register form-control', 'placeholder': 'Твое имя'}),
            'last_name': forms.TextInput(attrs={'class': 'input-register form-control', 'placeholder': 'Твоя фамилия'}),
        }
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and User.objects.filter(email=email).exclude(id=self.instance.id).exists():
            raise forms.ValidationError('This email is already in use.')
        return email