from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from body.models import Weight, BodyMeasurement

@login_required
def dashboard(request):

    if not request.user.profile.is_complete:
        return redirect("accounts:profile")


    weights = Weight.objects.filter(
        user=request.user
    ).order_by("date")

    measurements = BodyMeasurement.objects.filter(
        user=request.user
    ).order_by("date")

    context = {
        "weights_labels": [w.date.strftime("%d/%m") for w in weights],
        "weights_data": [float(w.weight) for w in weights],

        "measurements_labels": [m.date.strftime("%d/%m") for m in measurements],
        "waist_data": [float(m.waist) for m in measurements],
        "chest_data": [float(m.chest) for m in measurements],
        "arm_data": [float(m.left_arm) for m in measurements],
    }

    return render(request, "dashboard/dashboard.html", context)