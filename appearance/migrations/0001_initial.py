
import appearance.models
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='SiteSettings',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('site_name', models.CharField(default='فروشگاه', max_length=100, verbose_name='نام سایت')),
                ('slogan', models.CharField(blank=True, default='خرید آسان، تحویل سریع', max_length=200, verbose_name='شعار سایت')),
                ('logo', models.ImageField(blank=True, upload_to='appearance/', verbose_name='عکس لوگو')),
                ('favicon', models.ImageField(blank=True, upload_to='appearance/', verbose_name='عکس favicon')),
                ('primary_color', models.CharField(default='#6750a4', max_length=7, validators=[appearance.models.validate_hex_color], verbose_name='رنگ قالب')),
                ('theme', models.CharField(choices=[('light', 'روشن'), ('dark', 'تیره')], default='light', max_length=10, verbose_name='تم قالب')),
                ('font_family', models.CharField(choices=[('tahoma', 'Tahoma'), ('arial', 'Arial'), ('segoe', 'Segoe UI'), ('georgia', 'Georgia')], default='tahoma', max_length=20, verbose_name='فونت قالب')),
            ],
            options={
                'verbose_name': 'تنظیمات ظاهری سایت',
                'verbose_name_plural': 'تنظیمات ظاهری سایت',
            },
        ),
        migrations.CreateModel(
            name='UserAppearance',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('theme', models.CharField(blank=True, choices=[('light', 'روشن'), ('dark', 'تیره')], default='', max_length=10, verbose_name='تم نمایشی')),
                ('font_size', models.PositiveIntegerField(choices=[(90, 'کوچک'), (100, 'معمولی'), (110, 'بزرگ'), (125, 'خیلی بزرگ')], default=100, verbose_name='اندازه فونت')),
                ('primary_color', models.CharField(blank=True, default='', max_length=7, validators=[appearance.models.validate_hex_color], verbose_name='رنگ دلخواه')),
                ('font_family', models.CharField(blank=True, choices=[('tahoma', 'Tahoma'), ('arial', 'Arial'), ('segoe', 'Segoe UI'), ('georgia', 'Georgia')], default='', max_length=20, verbose_name='فونت دلخواه')),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='appearance', to=settings.AUTH_USER_MODEL, verbose_name='کاربر')),
            ],
            options={
                'verbose_name': 'شخصی\u200cسازی ظاهر کاربر',
                'verbose_name_plural': 'شخصی\u200cسازی ظاهر کاربران',
            },
        ),
    ]
