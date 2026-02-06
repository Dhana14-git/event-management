from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import QuoteRequest

# -----------------------------
# Tailwind CSS classes
# -----------------------------
TEXT_INPUT_CLASSES = (
    "w-full px-4 py-3 bg-gray-700 text-white "
    "border border-gray-600 rounded-lg "
    "focus:ring-2 focus:ring-yellow-500 focus:border-yellow-500 "
    "transition duration-200"
)

TEXTAREA_CLASSES = f"{TEXT_INPUT_CLASSES} h-32 resize-none"

# =========================================================
# 1️⃣ USER REGISTRATION FORM (Authentication)
# =========================================================
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Apply Tailwind styles to ALL fields manually
        for field in self.fields.values():
            field.widget.attrs.update({
                "class": TEXT_INPUT_CLASSES
            })

        self.fields["username"].widget.attrs["placeholder"] = "Username"
        self.fields["email"].widget.attrs["placeholder"] = "Email"
        self.fields["password1"].widget.attrs["placeholder"] = "Password"
        self.fields["password2"].widget.attrs["placeholder"] = "Confirm Password"
# =========================================================
# 2️⃣ QUOTE REQUEST FORM (Event Booking)
# =========================================================
class QuoteRequestForm(forms.ModelForm):
    class Meta:
        model = QuoteRequest
        fields = ['full_name', 'email', 'event_type', 'guest_count', 'details']

        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': TEXT_INPUT_CLASSES,
                'placeholder': 'e.g., John Smith'
            }),
            'email': forms.EmailInput(attrs={
                'class': TEXT_INPUT_CLASSES,
                'placeholder': 'e.g., name@example.com'
            }),
            'event_type': forms.Select(attrs={
                'class': TEXT_INPUT_CLASSES
            }),
            'guest_count': forms.NumberInput(attrs={
                'class': TEXT_INPUT_CLASSES,
                'placeholder': 'e.g., 250'
            }),
            'details': forms.Textarea(attrs={
                'class': TEXTAREA_CLASSES,
                'placeholder': (
                    'Tell us about your event details, location, '
                    'and preferred date range.'
                )
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Ensure model choices are applied
        self.fields['event_type'].choices = QuoteRequest.EVENT_CHOICES

        # Labels
        self.fields['full_name'].label = "Full Name"
        self.fields['email'].label = "Email Address"
        self.fields['event_type'].label = "Event Type"
        self.fields['guest_count'].label = "Number of Guests"
        self.fields['details'].label = "Event Details"

    def clean(self):
        cleaned_data = super().clean()
        guest_count = cleaned_data.get("guest_count")

        if guest_count is not None and guest_count <= 0:
            self.add_error(
                "guest_count",
                "Guest count must be greater than zero."
            )

        return cleaned_data
