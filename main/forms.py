import time
from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from .models import Contact


class ContactForm(forms.ModelForm):
    # Honeypot field - bots will likely fill this out; real users will not see it
    website_hp = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'autocomplete': 'off',
            'tabindex': '-1',
            'class': 'hp-field',
            'aria-hidden': 'true',
        }),
        label=''
    )

    # Hidden timestamp field to defeat instant automated spam bots
    timestamp = forms.CharField(
        required=False,
        widget=forms.HiddenInput()
    )

    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Full Name',
                'autocomplete': 'name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your.email@example.com',
                'autocomplete': 'email',
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject / Topic of Discussion',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your message, project idea, or inquiry here...',
                'rows': 5,
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.is_bound:
            self.fields['timestamp'].initial = str(int(time.time()))

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if len(name) < 2:
            raise ValidationError("Please provide a valid full name (at least 2 characters).")
        if len(name) > 100:
            raise ValidationError("Name cannot exceed 100 characters.")
        return name

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        try:
            validate_email(email)
        except ValidationError:
            raise ValidationError("Please enter a valid email address.")
        return email

    def clean_subject(self):
        subject = self.cleaned_data.get('subject', '').strip()
        if len(subject) < 3:
            raise ValidationError("Subject must be at least 3 characters long.")
        if len(subject) > 200:
            raise ValidationError("Subject cannot exceed 200 characters.")
        return subject

    def clean_message(self):
        message = self.cleaned_data.get('message', '').strip()
        if len(message) < 10:
            raise ValidationError("Please write a descriptive message of at least 10 characters.")
        if len(message) > 5000:
            raise ValidationError("Message is too long (maximum 5,000 characters).")
        return message

    def clean(self):
        cleaned_data = super().clean()

        # 1. Honeypot verification
        honeypot = cleaned_data.get('website_hp')
        if honeypot:
            raise ValidationError("Spam verification triggered. Please leave the verification field empty.")

        # 2. Timing check (if submitted faster than 1.5 seconds, likely an automated bot script)
        timestamp_raw = cleaned_data.get('timestamp')
        if timestamp_raw:
            try:
                submission_time = int(timestamp_raw)
                elapsed = int(time.time()) - submission_time
                if elapsed < 1:  # Submissions under 1 second
                    raise ValidationError("Form was submitted too quickly. Please take a moment to review before submitting.")
            except (ValueError, TypeError):
                pass

        return cleaned_data
