from django.shortcuts import redirect, render
from .form import CustomUserCreationForm
from django.contrib.auth import login, authenticate , logout
from django.contrib import messages
from .models import User

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')

            messages.success(request, f'Account created for {username}!')

            user = authenticate(
                request,
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password1']
            )
            login(request, user)
            return redirect('index')

    else:
        form = CustomUserCreationForm()

    return render(request, 'auth_app/register.html', {'form': form})




def login_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        try:
           user = User.objects.get(email=email)
           user = authenticate(request, email=email, password=password)
           if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('index')
           else:
                messages.error(request, 'Invalid email or password.')
        except User.DoesNotExist:
           messages.error(request, 'Invalid email or password.')
           return render(request, 'auth_app/login.html')   
        
    return render(request, 'auth_app/login.html')





def logout_view(request):
    logout(request)
    return redirect('login')
