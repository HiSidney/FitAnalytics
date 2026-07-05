from django import forms
from .models import Weight, BodyMeasurement

class WeightForm(forms.ModelForm):
    class Meta:
        model = Weight

        fields = ["weight", "date", "notes"]

        widgets = {
            "weight": forms.NumberInput(attrs={
                "class": "form-control",
                "step": "0.01",
                "placeholder": "Ex.: 1.75",
            }),

            "date": forms.DateInput(attrs={
                "type": "date",
                "class": "form-control",
            }),

            "notes": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
            }),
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
            "date": forms.DateInput(attrs={
                "type": "date",
                }),
        }