from django.shortcuts import render


def support_home(request):
    """Support page - directs users to chat widget"""
    return render(request, 'support/home.html')

