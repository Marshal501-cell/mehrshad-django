from .models import FONT_STACKS, SiteSettings


def appearance(request):
    site = SiteSettings.load()
    theme = site.theme
    color = site.primary_color
    font_stack = site.font_stack
    font_scale = 1
    if request.user.is_authenticated:
        prefs = getattr(request.user, 'appearance', None)
        if prefs is not None:
            if prefs.theme:
                theme = prefs.theme
            if prefs.primary_color:
                color = prefs.primary_color
            if prefs.font_family:
                font_stack = FONT_STACKS.get(prefs.font_family, font_stack)
            font_scale = prefs.font_size / 100
    return {
        'site_settings': site,
        'appearance': {
            'theme': theme,
            'primary_color': color,
            'font_stack': font_stack,
            'font_scale': font_scale,
        },
    }
