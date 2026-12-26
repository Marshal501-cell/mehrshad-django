from django import forms
from django.contrib import admin
from django.utils.html import format_html

from .models import SiteSettings, UserAppearance


class SiteSettingsForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = '__all__'
        widgets = {
            'primary_color': forms.TextInput(attrs={'type': 'color'}),
        }


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    form = SiteSettingsForm
    list_display = ('site_name', 'slogan', 'theme', 'font_family', 'color_preview', 'logo_preview')
    readonly_fields = ('logo_preview', 'favicon_preview')

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.display(description='رنگ قالب')
    def color_preview(self, obj):
        return format_html(
            '<span style="display:inline-block;width:22px;height:22px;border-radius:6px;'
            'border:1px solid #ccc;background:{};vertical-align:middle"></span> {}',
            obj.primary_color,
            obj.primary_color,
        )

    @admin.display(description='لوگو')
    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="height:48px">', obj.logo.url)
        return '—'

    @admin.display(description='favicon')
    def favicon_preview(self, obj):
        if obj.favicon:
            return format_html('<img src="{}" style="height:32px">', obj.favicon.url)
        return '—'


@admin.register(UserAppearance)
class UserAppearanceAdmin(admin.ModelAdmin):
    list_display = ('user', 'theme', 'font_size', 'primary_color', 'font_family')
