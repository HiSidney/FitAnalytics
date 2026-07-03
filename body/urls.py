from django.urls import path
from .views import WeightCreateView, BodyMeasurementCreateView

app_name = "body"

urlpatterns = [
    path(
        "weight/new/", 
        WeightCreateView.as_view(), 
        name="weight_create",
        ),
    path(
        "measurements/new/", 
        BodyMeasurementCreateView.as_view(), 
        name="measurement_create",
        ),
]