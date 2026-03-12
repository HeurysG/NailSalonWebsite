from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import EmailMessage
from django.conf import settings
from django.db.models import Case, When, IntegerField

from .models import Service, Gallery, Testimonial, Staff
from .forms import ContactForm


def home(request):
    featured_services = Service.objects.filter(is_featured=True)[:6]
    featured_testimonials = Testimonial.objects.filter(is_featured=True)[:3]
    featured_gallery = Gallery.objects.filter(is_featured=True).order_by("id")[:8]
    staff_members = Staff.objects.filter(is_active=True)[:4]

    context = {
        "featured_services": featured_services,
        "featured_testimonials": featured_testimonials,
        "featured_gallery": featured_gallery,
        "staff_members": staff_members,
    }
    return render(request, "salon/home.html", context)


def services(request):
    services_by_category = {}
    categories = Service.CATEGORY_CHOICES
    for code, name in categories:
        services_by_category[name] = Service.objects.filter(category=code)
    return render(request, "salon/services.html", {
        "services_by_category": services_by_category,
        "categories": categories,
    })


def service_detail(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    related_services = Service.objects.filter(category=service.category).exclude(id=service_id)[:3]
    return render(request, "salon/service_detail.html", {
        "service": service,
        "related_services": related_services,
    })


def gallery(request):
    gallery_items = Gallery.objects.all().order_by("id")
    categories = Gallery.objects.values_list("category", flat=True).distinct()
    category_filter = request.GET.get("category")
    if category_filter:
        gallery_items = gallery_items.filter(category=category_filter).order_by("id")
    return render(request, "salon/gallery.html", {
        "gallery_items": gallery_items,
        "categories": categories,
        "current_category": category_filter,
    })


def booking(request):
    cat_order = Case(
        When(category="natural_nails", then=0),
        When(category="nail_enhancements", then=1),
        When(category="kids_services", then=2),
        default=3,
        output_field=IntegerField(),
    )
    services = Service.objects.all().annotate(cat_order=cat_order).order_by("cat_order", "name")
    # Booking handled externally via Clover; this view is informational only.
    return render(request, "salon/booking.html", {"services": services})


def about(request):
    staff_members = Staff.objects.filter(is_active=True)
    testimonials = Testimonial.objects.filter(is_featured=True)[:6]
    return render(request, "salon/about.html", {
        "staff_members": staff_members,
        "testimonials": testimonials,
    })


def contact(request):
    if request.method == "POST":
        if request.POST.get("website"):
            return redirect("salon:contact")

        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            subject = form.cleaned_data["subject"]
            message = form.cleaned_data["message"]

            full_message = f"""
New contact form submission:

Name: {name}
Email: {email}
Subject: {subject}

Message:
{message}
"""

            email_message = EmailMessage(
                subject=f"[Sirena Contact] {subject}",
                body=full_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=["sirenabeautystudio1@gmail.com"],
            )
            email_message.reply_to = [email]
            email_message.extra_headers = {"Reply-To": email}

            try:
                email_message.send(fail_silently=False)
                messages.success(request, "Your message has been sent! We'll get back to you soon.")
            except Exception:
                messages.error(request, "Sorry, we couldn't send your message right now. Please try again later or call us directly.")

            return redirect("salon:contact")
        messages.error(request, "Please correct the errors below.")
    else:
        form = ContactForm()

    return render(request, "salon/contact.html", {"form": form})


def testimonials(request):
    testimonials = Testimonial.objects.all()
    return render(request, "salon/testimonials.html", {"testimonials": testimonials})

