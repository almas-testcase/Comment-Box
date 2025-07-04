from django import forms 
from .models import Comment_Model

class Comment_From(forms.ModelForm):
    class Meta:
        model = Comment_Model
        fields = '__all__'