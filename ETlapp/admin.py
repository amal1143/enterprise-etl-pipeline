from django.contrib import admin
from .models import ETLJob, ETLLog


@admin.register(ETLJob)
class ETLJobAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "source",
        "status",
        "records_loaded",
        "started_at",
        "completed_at",
    )

    list_filter = (
        "status",
        "source",
    )

    search_fields = (
        "name",
        "source",
    )


@admin.register(ETLLog)
class ETLLogAdmin(admin.ModelAdmin):

    list_display = (
        "job",
        "level",
        "message",
        "created_at",
    )

    list_filter = (
        "level",
    )

    search_fields = (
        "message",
    )