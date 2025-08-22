from django.shortcuts import render, HttpResponseRedirect, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from django.contrib.auth import login, authenticate, logout
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from login_app.forms import SignUpForms, UserProfileChange, UserProfilePic
from django.contrib.auth import update_session_auth_hash

# Create your views here.
def sign_up(request):
    registered = False
    form = SignUpForms()
    if request.method == "POST":
        form = SignUpForms(data=request.POST)
        
        if form.is_valid():
            form.save()
            registered = True


    dict = {'form': form, 'registered': registered}
    return render(request, 'login_app/signup.html', context=dict)

def login_page(request):
    form =AuthenticationForm()
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            
            user = authenticate(username=username, password=password)
            
            if user is not None:
                login(request, user)
                return HttpResponseRedirect(reverse('index'))
    
    dict = {'form': form}
    return render(request, 'login_app/login.html', context=dict)

@login_required
def logout_user(request):
    logout(request)
    return HttpResponseRedirect(reverse('index'))


@login_required
def profile(request):
    password_changed = request.session.pop('password_changed', False)
    return render(request, 'login_app/profile.html', context={'password_changed': password_changed})



@login_required
def user_change(request):
    current_user = request.user
    form = UserProfileChange(instance=current_user)
    if request.method =='POST':
        form = UserProfileChange(request.POST, instance = current_user)
        if form.is_valid():
            form.save()
            form = UserProfileChange(instance=current_user)
    return render(request, 'login_app/profile_change.html', context={'form':form})
    

@login_required
def change_password(request):
    current_user = request.user
    form = PasswordChangeForm(current_user)
    if request.method =="POST":
        form = PasswordChangeForm(current_user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, request.user)
            request.session['password_changed'] = True
            return HttpResponseRedirect(reverse('login_app:profile'))
    return render(request, 'login_app/password_change.html', context={'form': form})


@login_required
def user_profile_pic(request):
    form = UserProfilePic()
    if request.method == "POST":
        form = UserProfilePic(request.POST, request.FILES)
        if form.is_valid():
            user_obj = form.save(commit=False)
            user_obj.user = request.user
            user_obj.save()
            return HttpResponseRedirect(reverse('login_app:profile'))
    
    return render(request, 'login_app/user_profile_pic.html', context={'form':form})


def change_profile_pic(request):
    form = UserProfilePic(instance=request.user.user_profile)
    if request.method == 'POST':
        form = UserProfilePic(request.POST, request.FILES, instance=request.user.user_profile)
        if form.is_valid():
            user_obj = form.save(commit=False)
            user_obj.user = request.user
            user_obj.save()
            return HttpResponseRedirect(reverse('login_app:profile'))
    return render(request, 'login_app/user_profile_pic.html', context={'form': form})