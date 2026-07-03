from django.contrib import admin
from .models import ( 
    Weight, 
    BodyMeasurement,
    )

# Register your models here.
@admin.register(Weight)
class WeightAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "weight",
        "date",
    )

    search_fields = (
        "user__username",
    )

    list_filter = (
        "date",
    )

    ordering = (
        "-date",
    )

@admin.register(BodyMeasurement)
class BodyMeasurementAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "date",
        "chest",
        "waist",
        "hip",
    )

    fieldsets = (
        (
            "Informações",
            {
                "fields": (
                    "user",
                    "date",
                )
            },
        ),
        (
            "Medidas Superiores",
            {
                "fields": (
                    "neck",
                    "chest",
                    "left_arm",
                    "right_arm",
                )
            },
        ),
        (
            "Medidas Inferiores",
            {
                "fields": (
                    "waist",
                    "abdomen",
                    "hip",
                    "left_thigh",
                    "right_thigh",
                    "left_calf",
                    "right_calf",
                )
            },
        ),
    )

    search_fields = (
        "user__username",
    )

    list_filter = (
        "date",
    )

    ordering = (
        "-date",
    )