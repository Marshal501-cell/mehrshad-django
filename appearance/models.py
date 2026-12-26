import re

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

HEX_COLOR_RE = re.compile(r'^#[0-9a-fA-F]{6}$')

THEME_CHOICES = [
    ('light', 'روشن'),
    ('dark', 'تیره'),
]

FONT_CHOICES = [
    ('tahoma', 'Tahoma'),
    ('arial', 'Arial'),
    ('segoe', 'Segoe UI'),
    ('georgia', 'Georgia'),
]

FONT_STACKS = {
    'tahoma': "Tahoma, 'Segoe UI', sans-serif",
    'arial': "Arial, Tahoma, sans-serif",
    'segoe': "'Segoe UI', Tahoma, sans-serif",
    'georgia': "Georgia, Tahoma, serif",
}


def validate_hex_color(value):
    if value and not HEX_COLOR_RE.match(value):
        raise ValidationError('رنگ باید به صورت کد هگز باشد؛ مثل #6750a4')


class SiteSettings(models.Model):
    site_name = models.CharField('نام سایت', max_length=100, default='فروشگاه')
    slogan = models.CharField('شعار سایت', max_length=200, default='خرید آسان، تحویل سریع', blank=True)
    logo = models.ImageField('عکس لوگو', upload_to='appearance/', blank=True)
    favicon = models.ImageField('عکس favicon', upload_to='appearance/', blank=True)
    primary_color = models.CharField('رنگ قالب', max_length=7, default='#6750a4', validators=[validate_hex_color])
    theme = models.CharField('تم قالب', max_length=10, choices=THEME_CHOICES, default='light')
    font_family = models.CharField('فونت قالب', max_length=20, choices=FONT_CHOICES, default='tahoma')

    class Meta:
        verbose_name = 'تنظیمات ظاهری سایت'
        verbose_name_plural = 'تنظیمات ظاهری سایت'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    @property
    def font_stack(self):
        return FONT_STACKS.get(self.font_family, FONT_STACKS['tahoma'])

    def __str__(self):
        return self.site_name


class UserAppearance(models.Model):
    FONT_SIZE_CHOICES = [
        (90, 'کوچک'),
        (100, 'معمولی'),
        (110, 'بزرگ'),
        (125, 'خیلی بزرگ'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='appearance',
        verbose_name='کاربر',
    )
    theme = models.CharField('تم نمایشی', max_length=10, choices=THEME_CHOICES, blank=True, default='')
    font_size = models.PositiveIntegerField('اندازه فونت', choices=FONT_SIZE_CHOICES, default=100)
    primary_color = models.CharField(
        'رنگ دلخواه', max_length=7, blank=True, default='', validators=[validate_hex_color]
    )
    font_family = models.CharField(
        'فونت دلخواه', max_length=20, choices=FONT_CHOICES, blank=True, default=''
    )

    class Meta:
        verbose_name = 'شخصی‌سازی ظاهر کاربر'
        verbose_name_plural = 'شخصی‌سازی ظاهر کاربران'

    def __str__(self):
        return f'ظاهر {self.user}'
