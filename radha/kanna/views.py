from django.shortcuts import render, redirect
from .models import krishna
from .forms import madan

def radhe(request):
    return render(request, 'leet.html')

def mohan(request):
    form = madan(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('krishna')

    return render(request, 'code.html', {
        'form': form,
        'contact': krishna.objects.all()
    })