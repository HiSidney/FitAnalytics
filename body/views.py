from django.shortcuts import render
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages

from .models import Weight, BodyMeasurement
from .forms import WeightForm, BodyMeasurementForm

# Create your views here.
class WeightCreateView(LoginRequiredMixin, CreateView):

    model = Weight
    form_class = WeightForm
    template_name = "body/weight_form.html"
    success_url = reverse_lazy("body:weights")

    def get_queryset(self):
        return Weight.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["weights"] = (
            Weight.objects
            .filter(user=self.request.user)
            .order_by("-date")
        )

        return context

    def form_valid(self, form):
        form.instance.user = self.request.user

        messages.success(
            self.request,
            "Peso registrado com sucesso!"
        )

        return super().form_valid(form)


class WeightUpdateView(UpdateView):

    def get_queryset(self):
        return Weight.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["weights"] = (
            Weight.objects
            .filter(user=self.request.user)
            .order_by("-date")
        )

        return context

    model = Weight

    form_class = WeightForm

    template_name = "body/weight_form.html"

    success_url = reverse_lazy("body:weights")


class WeightDeleteView(LoginRequiredMixin, DeleteView):

    model = Weight

    success_url = reverse_lazy("body:weights")

    def get_queryset(self):
        return Weight.objects.filter(
            user=self.request.user
        )



class BodyMeasurementCreateView(LoginRequiredMixin, CreateView):

    model = BodyMeasurement

    form_class = BodyMeasurementForm

    template_name = "body/bodymeasurement_form.html"

    success_url = reverse_lazy("body:measurements")

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["measurements"] = (
            BodyMeasurement.objects
            .filter(user=self.request.user)
            .order_by("-date", "-id")
        )

        return context

    def form_valid(self, form):

        form.instance.user = self.request.user

        messages.success(
            self.request,
            "Medidas registradas com sucesso!"
        )

        return super().form_valid(form)



class BodyMeasurementUpdateView(LoginRequiredMixin, UpdateView):

    model = BodyMeasurement

    form_class = BodyMeasurementForm

    template_name = "body/bodymeasurement_form.html"

    success_url = reverse_lazy("body:measurements")

    def get_queryset(self):

        return BodyMeasurement.objects.filter(
            user=self.request.user
        )

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["measurements"] = (
            BodyMeasurement.objects
            .filter(user=self.request.user)
            .order_by("-date", "-id")
        )

        return context


class BodyMeasurementDeleteView(LoginRequiredMixin, DeleteView):

    model = BodyMeasurement

    success_url = reverse_lazy("body:measurements")

    def get_queryset(self):

        return BodyMeasurement.objects.filter(
            user=self.request.user
        )
    