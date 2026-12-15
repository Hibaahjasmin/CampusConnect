
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .models import Event
from .forms import RegistrationForm



def home(request):
    events = Event.objects.all().order_by('date')
    form = RegistrationForm()

    if request.method == 'POST':
        event_id = request.POST.get('event_id')
        event = get_object_or_404(Event, id=event_id)

        form = RegistrationForm(request.POST)

        if form.is_valid():
            registration = form.save(commit=False)
            registration.event = event
            registration.save()

            messages.success(
                request,
                f'Registration successful! You registered for {event.title}.'
            )

            return redirect('home')

        return render(request, 'home.html', {
            'events': events,
            'form': form,
            'open_modal_id': event.id,
        })

    return render(request, 'home.html', {
        'events': events,
        'form': form,
    })


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request,
                'Your account has been created successfully!'
            )

            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })


