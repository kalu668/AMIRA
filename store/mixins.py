"""
Store Mixins
Reusable mixins for common view functionality.
"""
from django.shortcuts import redirect
from django.contrib import messages


class ShopLoginRequiredMixin:
    """
    Mixin that redirects unauthenticated users to signup page
    with a friendly message about needing to login to browse.
    """
    redirect_url = 'accounts:signup'
    redirect_message = 'Please create an account or login to browse our collection.'
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, self.redirect_message)
            return redirect(self.redirect_url)
        return super().dispatch(request, *args, **kwargs)


class AjaxResponseMixin:
    """Mixin to handle both AJAX and regular requests"""
    
    def is_ajax(self):
        return self.request.headers.get('X-Requested-With') == 'XMLHttpRequest'
