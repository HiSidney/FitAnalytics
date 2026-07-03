from django import forms
from .models import Weight, BodyMeasurement

class WeightForm(forms.ModelForm):
    class Meta:
        model = Weight
        fields = ["weight", "date", "notes"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }

class BodyMeasurementForm(forms.ModelForm):
    class Meta:
        model = BodyMeasurement
        fields = [
            "date",
            "neck",
            "chest",
            "waist",
            "abdomen",
            "hip",
            "left_arm",
            "right_arm",
            "left_forearm",
            "right_forearm",
            "left_thigh",
            "right_thigh",
            "left_calf",
            "right_calf",
        ]

        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }