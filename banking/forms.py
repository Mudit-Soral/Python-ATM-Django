from django import forms

class AmountForm(forms.Form):
    amount = forms.DecimalField(max_digits=10, decimal_places=2)