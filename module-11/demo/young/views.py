# Name: Scott Young
# Assignment: CSD 325 - Module 11.2 Django Basics
# Description: Display a custom greeting using Django.

from django.http import HttpResponse


def home(request):
    return HttpResponse("Young says Hello!")