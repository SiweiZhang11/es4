from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    # Hidden from people; bots that fill in every field reveal themselves.
    website = forms.CharField(required=False)

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'topic', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'autocomplete': 'name'}),
            'email': forms.EmailInput(attrs={'autocomplete': 'email'}),
            'message': forms.Textarea(attrs={'rows': 7}),
        }
        labels = {'name': 'Your name', 'email': 'Email address', 'topic': 'What is it about?'}

    @property
    def is_spam(self):
        return bool(self.cleaned_data.get('website'))
