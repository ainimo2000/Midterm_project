from django.shortcuts import render
from .forms import SMSForm

def send_sms(request):
    result = ''
    form = SMSForm(request.POST or None)
    if form.is_valid():
        result = 'Input is correct. SMS sending is not connected yet.'
    return render(request, 'sms_app/send.html', {'form': form, 'result': result})