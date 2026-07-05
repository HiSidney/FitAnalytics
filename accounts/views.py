from django.contrib.auth import login
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.dispatch import receiver
from django.db.models.signals import post_save

from .forms import RegisterForm, LoginForm, ProfileForm
from .models import Profile

class RegisterView(CreateView):

    model = User
    form_class = RegisterForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("dashboard:home")

    def form_valid(self, form):

        response = super().form_valid(form)

        login(self.request, self.object)

        return response
    

class UserLoginView(LoginView):

    form_class = LoginForm

    template_name = "accounts/login.html"

    redirect_authenticated_user = True

class ProfileUpdateView(LoginRequiredMixin, UpdateView):

    model = Profile

    form_class = ProfileForm

    template_name = "accounts/profile.html"

    success_url = reverse_lazy("dashboard:home")

    def get_object(self):
        return self.request.user.profile