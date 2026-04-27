"""Custom template tags for store app"""
from django import template
from django.templatetags.static import static

register = template.Library()


@register.filter
def product_image_url(image_field):
    """
    Convert product image field to proper URL.
    If it's a relative path like 'products/image.jpg', serve from static.
    If it's already a URL, return as-is.
    """
    if not image_field:
        return static('images/placeholder.jpg')
    
    img_str = str(image_field)
    
    # Already a full URL
    if img_str.startswith('http'):
        return img_str
    
    # Relative path - serve from static
    return static(img_str)


@register.simple_tag
def get_product_image(product):
    """Get the main product image URL"""
    if product.image:
        img_str = str(product.image)
        if img_str.startswith('http'):
            return img_str
        return static(img_str)
    return static('images/placeholder.jpg')
