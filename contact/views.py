from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import ContactForm
from .models import OfficeLocation


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            submission = form.save()
            send_mail(
                subject=f"New Contact Form Submission: {submission.subject or 'General Inquiry'}",
                message=(
                    f"Name: {submission.name}\n"
                    f"Email: {submission.email}\n"
                    f"Phone: {submission.phone}\n\n"
                    f"{submission.message}"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_NOTIFICATION_EMAIL],
                fail_silently=True,
            )
            messages.success(request, "Thank you — your message has been received. We'll be in touch soon.")
            return redirect("contact:contact")
    else:
        form = ContactForm()

    context = {
        "form": form,
        "office_locations": OfficeLocation.objects.filter(is_active=True),
    }
    return render(request, "contact/contact.html", context)
