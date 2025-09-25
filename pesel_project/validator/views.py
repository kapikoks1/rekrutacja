from django.shortcuts import render
from .forms import PeselForm
from .utils import validate_pesel

def home(request):
    result = None
    birth_date = None
    gender = None

    if request.method == 'POST':
        form = PeselForm(request.POST)
        if form.is_valid():
            pesel = form.cleaned_data['pesel']
            result, birth_date, gender = validate_pesel(pesel)
    else:
        form = PeselForm()

    return render(request, 'validator/home.html', {
        'form': form,
        'result': result,
        'birth_date': birth_date,
        'gender': gender
    })
