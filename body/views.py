from django.shortcuts import render
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages

from .models import Weight, BodyMeasurement
from .forms import WeightForm, BodyMeasurementForm

# Create your views here.
class WeightCreateView(LoginRequiredMixin, CreateView):
    model = Weight
    form_class = WeightForm
    template_name = "body/weight_form.html"

    # def get_success_url(self):
    #     return reverse("dashboard:home")

    success_url = reverse_lazy("dashboard:home")

    def form_valid(self, form):
        form.instance.user = self.request.user

        messages.success(
            self.request,
            "Peso registrado com sucesso!"
        )

        return super().form_valid(form)



class BodyMeasurementCreateView(LoginRequiredMixin, CreateView):
    model = BodyMeasurement
    form_class = BodyMeasurementForm

    template_name = "body/bodymeasurement_form.html"

    success_url = reverse_lazy("dashboard:home")

    def form_valid(self, form):
        form.instance.user = self.request.user

        messages.success(
            self.request,
            "Medidas registradas com sucesso!"
        )

        return super().form_valid(form)
