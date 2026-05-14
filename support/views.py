from django.shortcuts import render


def support_home(request):
    """
    Support page - directs users to Tawk.to chat widget.
    The Tawk.to widget is automatically loaded site-wide via base template.
    This page provides FAQ and contact info while chat is available.
    """
    return render(request, 'support/home.html')


