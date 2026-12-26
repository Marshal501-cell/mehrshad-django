from django import forms

from .models import FONT_CHOICES, THEME_CHOICES, UserAppearance


class UserAppearanceForm(forms.ModelForm):
    theme = forms.ChoiceField(
        label='تم نمایشی',
        choices=[('', 'مثل تنظیمات سایت')] + THEME_CHOICES,
        required=False,
    )
    font_family = forms.ChoiceField(
        label='فونت',
        choices=[('', 'مثل تنظیمات سایت')] + FONT_CHOICES,
        required=False,
    )
    use_site_color = forms.BooleanField(label='استفاده از رنگ سایت', required=False)

    class Meta:
        model = UserAppearance
        fields = ['theme', 'font_size', 'primary_color', 'font_family']
        widgets = {
            'primary_color': forms.TextInput(attrs={'type': 'color'}),
        }

    def clean(self):
        cleaned = super().clean()
        if cleaned.get('use_site_color'):
            cleaned['primary_color'] = ''
        return cleaned
