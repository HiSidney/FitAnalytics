from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Weight, BodyMeasurement
from .forms import WeightForm, BodyMeasurementForm

# Create your views here.
class WeightCreateView(LoginRequiredMixin, CreateView):
    model = Weight
    form_class = WeightForm
    template_name = "body/weight_form.html"
    sucess_url = reverse_lazy("dashboard")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)



class BodyMeasurementCreateView(LoginRequiredMixin, CreateView):
    model = BodyMeasurement
    form_class = BodyMeasurementForm
    template_name = "body/bodymeasurement_form.html"
    success_url = reverse_lazy("dashboard")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
