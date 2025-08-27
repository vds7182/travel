from django.shortcuts import render

def index(request):
    context = {
        'title': 'Travel',
    }
    return render(request,'pages/main.html',context)