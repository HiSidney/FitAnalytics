from django.urls import path
from .views import (
    WeightCreateView, 
    WeightDeleteView, 
    WeightUpdateView,
    BodyMeasurementCreateView, 
    BodyMeasurementUpdateView,
    BodyMeasurementDeleteView,
    )

app_name = "body"

urlpatterns = [
    path(
        "weights/", 
        WeightCreateView.as_view(), 
        name="weights",
    ),
    path(
        "weights/<int:pk>/edit/", 
        WeightUpdateView.as_view(), 
        name="weight_edit",
    ),
    path(
        "weights/<int:pk>/delete/", 
        WeightDeleteView.as_view(), 
        name="weight_delete",
    ),
    path(
        "measurements/",
        BodyMeasurementCreateView.as_view(),
        name="measurements",
    ),
    path(
        "measurements/<int:pk>/edit/",
        BodyMeasurementUpdateView.as_view(),
        name="measurement_edit",
    ),
    path(
        "measurements/<int:pk>/delete/",
        BodyMeasurementDeleteView.as_view(),
        name="measurement_delete",
    ),
]