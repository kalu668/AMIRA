from django.contrib import admin
from django.urls import path
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from store.models import Product, ProductImage, Category
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
import os
from PIL import Image
import io

@user_passes_test(lambda u: u.is_superuser)
def bulk_image_upload_view(request):
    """Bulk image upload interface for admin"""
    if request.method == 'POST':
        uploaded_files = request.FILES.getlist('images')
        product_id = request.POST.get('product')
        auto_create_product = request.POST.get('auto_create', False)
        
        if not uploaded_files:
            messages.error(request, 'No images were uploaded.')
            return redirect('admin:bulk_image_upload')
        
        uploaded_count = 0
        skipped_count = 0
        
        for uploaded_file in uploaded_files:
            try:
                # Validate image
                try:
                    img = Image.open(uploaded_file)
                    img.verify()
                    uploaded_file.seek(0)  # Reset file pointer
                except Exception:
                    skipped_count += 1
                    continue
                
                if product_id:
                    # Associate with existing product
                    product = Product.objects.get(id=product_id)
                    
                    # Create ProductImage
                    ProductImage.objects.create(
                        product=product,
                        image=uploaded_file,
                        variation_type='main',
                        alt_text=f"{product.name} - {uploaded_file.name}",
                        order=ProductImage.objects.filter(product=product).count()
                    )
                    uploaded_count += 1
                    
                elif auto_create_product:
                    # Auto-create product from filename
                    base_name = os.path.splitext(uploaded_file.name)[0]
                    
                    # Try to find existing category or use default
                    default_category = Category.objects.first()
                    if not default_category:
                        messages.error(request, 'No categories exist. Create at least one category first.')
                        break
                    
                    # Create product
                    product = Product.objects.create(
                        name=base_name.replace('_', ' ').replace('-', ' ').title(),
                        category=default_category,
                        description=f"Beautiful gold jewelry piece - {base_name}",
                        karat='22k',
                        weight_grams=10.0,
                        price=1000.00,
                        stock_quantity=1,
                        image=uploaded_file
                    )
                    
                    uploaded_count += 1
                else:
                    # Just upload to gallery (orphan images for later assignment)
                    skipped_count += 1
                    
            except Exception as e:
                messages.warning(request, f'Error processing {uploaded_file.name}: {str(e)}')
                skipped_count += 1
        
        if uploaded_count > 0:
            messages.success(request, f'Successfully uploaded {uploaded_count} image(s).')
        if skipped_count > 0:
            messages.warning(request, f'{skipped_count} image(s) were skipped.')
        
        return redirect('admin:bulk_image_upload')
    
    # GET request - show upload form
    products = Product.objects.filter(is_active=True).order_by('-created_at')[:50]
    context = {
        'products': products,
        'has_permission': True,
        'site_header': 'AMIRA Jewelers Administration',
        'site_title': 'Bulk Image Upload',
        'title': 'Bulk Image Upload',
    }
    return render(request, 'admin/bulk_image_upload.html', context)


# Register custom admin URL
def register_bulk_upload_urls():
    """Add bulk upload URL to admin"""
    from django.contrib import admin
    from django.urls import path
    
    original_get_urls = admin.site.get_urls
    
    def get_urls():
        custom_urls = [
            path('bulk-image-upload/', bulk_image_upload_view, name='bulk_image_upload'),
        ]
        return custom_urls + original_get_urls()
    
    admin.site.get_urls = get_urls
