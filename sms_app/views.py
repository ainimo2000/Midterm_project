from django.shortcuts import render
from .forms import SMSForm
from .models import Message

def send_sms(request):
    result = ''
    form = SMSForm(request.POST or None)
    if form.is_valid():
        Message.objects.create(**form.cleaned_data)
        result = 'Saved. SMS sending is not connected yet.'
    history = Message.objects.order_by('-created')[:10]
    return render(request, 'sms_app/send.html', {'form': form, 'result': result, 'history': history})
