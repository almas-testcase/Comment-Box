from django.shortcuts import render ,redirect
from .models import Comment_Model
from .forms import Comment_From

# Create your views here.
def home(request):
    all_comment = Comment_Model.objects.all()
    if request.method == 'POST':
        form = Comment_From(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')  # Redirect after POST
    else:
        form = Comment_From()
    return render(request, 'home.html' , {'form' : form, 'all_comments': all_comment})