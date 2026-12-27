from .sms import send_message
from django.shortcuts import render
from .forms import SMSForm
from .models import Message

def send_sms(request):
    result = ''
    form = SMSForm(request.POST or None)
    if form.is_valid():
        status, result = send_message(**form.cleaned_data)
        Message.objects.create(status=status, **form.cleaned_data)
    history = Message.objects.order_by('-created')[:10]
    return render(request, 'sms_app/send.html', {'form': form, 'result': result, 'history': history})