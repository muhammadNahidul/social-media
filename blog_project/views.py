from django.http import HttpResponse
from django.shortcuts import HttpResponseRedirect, redirect
from django.urls import reverse

def index(request):
    return HttpResponseRedirect(reverse('blog_app:blog_list'))