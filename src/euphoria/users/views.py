from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.http.response import HttpResponseRedirect
from users.forms import UserForm
from django.contrib.auth.models import User
from django.utils.http import url_has_allowed_host_and_scheme


def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        next_url = request.POST.get('next')  # Retrieve 'next' from POST

        if username and password:
            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth_login(request, user)

                # ✅ Redirect to 'next' if it's safe, else home
                if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                    return redirect(next_url)
                return redirect("/")  # Default to home if no valid next

        # Failed login
        context = {
            "error": True,
            "message": "Invalid username or password",
            "next": next_url  # Keep next in context to repopulate form
        }
        return render(request, "auth/login.html", context=context)

    else:
        # GET request: check for ?next=
        next_url = request.GET.get("next", "")
        return render(request, "auth/login.html", {"next": next_url})


def logout(request):
    auth_logout(request)
    return HttpResponseRedirect("/")






def signup(request):
    if request.method == "POST":
        form = UserForm(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save(commit=False)


            user = User.objects.create_user(
                first_name=instance.first_name,
                username=instance.username,
                password=instance.password,
                email=instance.email,
            )


            from .models import UserProfile
            profile_image = form.cleaned_data.get('profile_image')
            UserProfile.objects.create(user=user, profile_image=profile_image)

            user = authenticate(request, username=instance.username, password=instance.password)
            auth_login(request, user)

            return HttpResponseRedirect("/")
        else:
            pass

    form = UserForm()
    context = {
        "form": form,
    }
    return render(request, "auth/signup.html", context=context)
