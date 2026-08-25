from django.db import models


class ETLJob(models.Model):

    STATUS_CHOICES = [
        ("RUNNING", "Running"),
        ("SUCCESS", "Success"),
        ("FAILED", "Failed"),
    ]

    name = models.CharField(
    max_length=150,
    default="Customer ETL",
)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="RUNNING",
    )

    source = models.CharField(
        max_length=100,
        default="Unknown",
    )

    records_loaded = models.PositiveIntegerField(
        default=0
    )

    started_at = models.DateTimeField(
        auto_now_add=True
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    error_message = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.name} - {self.status}"


class ETLLog(models.Model):

    LEVEL_CHOICES = [
        ("INFO", "Info"),
        ("WARNING", "Warning"),
        ("ERROR", "Error"),
        ("SUCCESS", "Success"),
    ]

    job = models.ForeignKey(
        ETLJob,
        on_delete=models.CASCADE,
        related_name="logs"
    )

    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default="INFO",
    )

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.level} - {self.message[:50]}"