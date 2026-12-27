from django import forms

class SMSForm(forms.Form):
    phone = forms.RegexField(
        regex=r'^\+639\d{9}$',
        label='Phone number',
        error_messages={'invalid': 'Use this format: +639XXXXXXXXX'},
    )
    message = forms.CharField(max_length=160, widget=forms.Textarea)