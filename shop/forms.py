from django import forms
from .models import Order, Coupon


class OrderCreateForm(forms.ModelForm):
    """Форма создания заказа"""
    
    class Meta:
        model = Order
        fields = ['first_name', 'last_name', 'email', 'address', 'postal_code', 'city', 'phone']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите имя'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите фамилию'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Введите email'}),
            'address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите адрес'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите почтовый индекс'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите город'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите телефон'}),
        }


class CouponApplyForm(forms.Form):
    """Форма применения купона"""
    code = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите код купона'
        }),
        label='Код купона'
    )
