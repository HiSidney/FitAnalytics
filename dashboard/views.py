from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


@login_required
def dashboard(request):

    if not request.user.profile.is_complete:
        return redirect("accounts:profile")

    return render(
        request,
        "dashboard/dashboard.html",
    )