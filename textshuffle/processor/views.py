from django.shortcuts import render
from .forms import UploadFileForm
from .utils import shuffle_text

def home(request):
    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            file = request.FILES['file']
            text = file.read().decode('utf-8')
            shuffled_text = shuffle_text(text)
            return render(request, 'processor/result.html', {'shuffled_text': shuffled_text})
    else:
        form = UploadFileForm()
    return render(request, 'processor/home.html', {'form': form})
