from django.shortcuts import redirect, render

from .forms import RegisterForm
from .models import ContactMessage


def contact(request):
    registered = request.session.pop('registered', False)
    active_tab = 'login'
    register_form = RegisterForm()
    if request.method == 'POST':
        if request.POST.get('form_type') == 'register':
            register_form = RegisterForm(request.POST)
            active_tab = 'register'
            if register_form.is_valid():
                register_form.save()
                request.session['registered'] = True
                return redirect('contact')
        else:
            ContactMessage.objects.create(
                firstname=request.POST.get('first_name', ''),
                lastname=request.POST.get('last_name', ''),
                email=request.POST.get('email', ''),
                phone=request.POST.get('phone', ''),
                message=request.POST.get('message', ''),
            )
            request.session['contact_sent'] = True
            return redirect('contact')
    submitted = request.session.pop('contact_sent', False)
    if registered:
        active_tab = 'register'
    elif submitted:
        active_tab = 'contact'
    return render(request, 'contact.html', {'submitted': submitted, 'registered': registered, 'register_form': register_form, 'active_tab': active_tab})
