from django.shortcuts import render, redirect
from .models import Skill, Project
from .forms import ContactForm


def home(request):
    skills = Skill.objects.all().order_by('-level')
    projects = Project.objects.all().order_by('-created_at')
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thank_you')
    else:
        form = ContactForm()
    return render(request, 'core/home.html', {'skills': skills, 'projects': projects, 'form': form})


def thank_you(request):
    return render(request, 'core/thank_you.html')
