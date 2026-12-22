
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, authenticate
from .models import Event
from .forms import RegistrationForm, RegisterForm, LoginForm
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import EventSerializer



def home(request):
    form = RegistrationForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        registration = form.save(commit=False)
        registration.event = get_object_or_404(Event, id=request.POST.get('event_id'))
        registration.save()
        return redirect('home')

    return render(request, 'home.html', {
        'events': Event.objects.all().order_by('date'),
        'form': form
    })

def register(request):
    form = RegisterForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('login')

    return render(request, 'registration/register.html', {'form': form})




@api_view(['GET'])
def event_list(request):
    events = Event.objects.all()
    serializer = EventSerializer(events, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def create_event(request):
    serializer = EventSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors)

@api_view(['PUT'])
def update_event(request, id):
    event = get_object_or_404(Event, id=id)
    serializer = EventSerializer(event, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors)

