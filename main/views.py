from django.shortcuts import render

def index(request):
    context={}
    return render(request,'index.html',context)

# Create your views here.
def tz(request):
    context={}
    return render(request,'tz.html',context)


def play(request):
    context={}
    return render(request,'play.html',context)

def kompaniya(request):
    context={}
    return render(request,'kompaniya.html',context)

def vaksi(request):
    context={}
    return render(request,'vaksi.html',context)

def chat(request):
    context={}
    return render(request,'chat.html',context)

def bil(request):
    context={}
    return render(request,'bil.html',context)

def cv(request):
    context={}
    return render(request,'cv.html',context)

def home(request):
    context={}
    return render(request,'home.html',context)

def user(request):
    context={}
    return render(request,'home.html',context)