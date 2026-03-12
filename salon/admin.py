from django.contrib import admin
from .models import Service, Gallery, Testimonial, Staff

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'duration', 'is_featured', 'created_at']
    list_filter = ['category', 'is_featured', 'created_at']
    search_fields = ['name', 'description']
    list_editable = ['is_featured', 'price']
    ordering = ['category', 'name']

@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_featured', 'created_at']
    list_filter = ['category', 'is_featured', 'created_at']
    search_fields = ['title', 'description']
    list_editable = ['is_featured']
    ordering = ['-created_at']

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'rating', 'is_featured', 'created_at']
    list_filter = ['rating', 'is_featured', 'created_at']
    search_fields = ['customer_name', 'comment']
    list_editable = ['is_featured', 'rating']
    ordering = ['-created_at']

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'experience_years', 'is_active', 'created_at']
    list_filter = ['position', 'is_active', 'created_at']
    search_fields = ['name', 'position', 'bio', 'specialties']
    list_editable = ['is_active']
    ordering = ['name']
