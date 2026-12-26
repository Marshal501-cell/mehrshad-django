from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import UserAppearanceForm
from .models import SiteSettings, UserAppearance


@login_required
def personalize(request):
    prefs, _ = UserAppearance.objects.get_or_create(user=request.user)
    saved = request.session.pop('appearance_saved', False)
    if request.method == 'POST':
        form = UserAppearanceForm(request.POST, instance=prefs)
        if form.is_valid():
            form.save()
            request.session['appearance_saved'] = True
            return redirect('personalize')
    else:
        form = UserAppearanceForm(
            instance=prefs,
            initial={
                'primary_color': prefs.primary_color or SiteSettings.load().primary_color,
                'use_site_color': not prefs.primary_color,
            },
        )
    return render(request, 'appearance/personalize.html', {'form': form, 'saved': saved})
