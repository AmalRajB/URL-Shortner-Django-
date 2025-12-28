from django import forms
from.models import shorturl

class shorturlform(forms.ModelForm):
    class Meta:
        model = shorturl
        fields =['title','original_url']
        
class searchform(forms.Form):
    title = forms.CharField(max_length=100)        