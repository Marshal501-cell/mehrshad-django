from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import RegisterForm
from .models import ContactMessage


def contact(request):
    registered = request.session.pop('registered', False)
    active_tab = 'login'
    register_form = RegisterForm()
    login_error = ''
    next_url = request.GET.get('next', '')
    if request.method == 'POST':
        form_type = request.POST.get('form_type')
        if form_type == 'login':
            username = request.POST.get('username', '').strip()
            password = request.POST.get('password', '')
            next_url = request.POST.get('next', '')
            user = authenticate(request, username=username, password=password)
            if user is None and '@' in username:
                account = User.objects.filter(email__iexact=username).first()
                if account is not None:
                    user = authenticate(request, username=account.username, password=password)
            if user is not None:
                login(request, user)
                if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                    return redirect(next_url)
                return redirect('home')
            login_error = 'نام کاربری یا رمز عبور اشتباه است.'
        elif form_type == 'register':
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
    return render(request, 'contact.html', {
        'submitted': submitted,
        'registered': registered,
        'register_form': register_form,
        'active_tab': active_tab,
        'login_error': login_error,
        'next_url': next_url,
    })


@require_POST
def logout_view(request):
    logout(request)
    return redirect('home')
