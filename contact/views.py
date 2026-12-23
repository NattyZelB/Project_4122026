from django.contrib import messages
from django.shortcuts import redirect, render
from .models import Contact
from django.conf import settings
from django.core.mail import send_mail

def _detect_lang(request):
    post_lang = (request.POST.get("lang") or "").strip().lower()
    if post_lang in ("en", "nl", "fr"):
        return post_lang

    referer = (request.META.get("HTTP_REFERER") or "").lower()
    if "/nl" in referer or "contact_nl" in referer:
        return "nl"
    if "/fr" in referer or "contact_fr" in referer:
        return "fr"
    return "en"


def _redirect_target(request, lang_code):
    redirect_map = {
        "en": "contact_En",
        "nl": "contact_Nl",
        "fr": "contact_Fr",
    }
    return request.META.get("HTTP_REFERER") or redirect_map.get(lang_code, "contact_En")


def inquiry(request):
    if request.method != "POST":
        return redirect("contact_En")

    full_name = request.POST.get("full_name", "").strip()
    company_name = request.POST.get("company_name", "").strip()
    email = request.POST.get("email", "").strip()
    phone = request.POST.get("phone", "").strip()
    subjects = request.POST.get("subjects", "").strip()
    message = request.POST.get("message", "").strip()

    lang_code = _detect_lang(request)
    redirect_target = _redirect_target(request, lang_code)

    required_fields = {
        "full_name": full_name,
        "email": email,
        "subjects": subjects,
        "message": message,
    }
    error_messages = {
        "en": "Please fill in all required fields.",
        "nl": "Vul alstublieft alle verplichte velden in.",
        "fr": "Veuillez remplir tous les champs obligatoires.",
    }

    if not all(required_fields.values()):
        messages.error(
            request,
            error_messages.get(lang_code, error_messages["en"]),
            extra_tags="contact",
        )
        return redirect(redirect_target)

    Contact.objects.create(
        full_name=full_name,
        company_name=company_name,
        email=email,
        phone=phone,
        subjects=subjects,
        message=message,
    )

    EMAIL_TEMPLATES = {
        "en": (
            "Thank you for your contact",
            "We have received your message and will contact you shortly.",
        ),
        "nl": (
            "Bedankt voor uw bericht",
            "Wij hebben uw aanvraag ontvangen en nemen spoedig contact met u op.",
        ),
        "fr": (
            "Merci pour votre message",
            "Nous avons bien reçu votre demande et vous contacterons prochainement.",
        ),
    }

    subject, body = EMAIL_TEMPLATES.get(lang_code, EMAIL_TEMPLATES["en"])

    send_mail(
        subject,
        body,
        settings.DEFAULT_FROM_EMAIL or "nattananphermsin@gmail.com",
        [email],  # อีเมลจากฟอร์มของลูกค้า
        fail_silently=False,
    )

    success_messages = {
        "en": "You request has been submitted, we will contact you later!",
        "nl": "Uw aanvraag is ingediend, wij nemen later contact met u op!",
        "fr": "Votre demande a bien été envoyée, nous vous contacterons plus tard !",
    }
    messages.success(
        request,
        success_messages.get(lang_code, success_messages["en"]),
        extra_tags="contact",
    )
    return redirect(redirect_target)


def contact_En(request):
    return render(request, "contact_En.html", {"lang": "en"})


def contact_Nl(request):
    return render(request, "contact_Nl.html", {"lang": "nl"})


def contact_Fr(request):
    return render(request, "contact_Fr.html", {"lang": "fr"})


