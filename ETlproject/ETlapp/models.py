from django.db import models


class ETLJob(models.Model):

    STATUS_CHOICES = [
        ("SUCCESS", "Success"),
        ("RUNNING", "Running"),
        ("FAILED", "Failed"),
    ]

    job_name = models.CharField(max_length=200)
    source = models.CharField(max_length=100)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="RUNNING"
    )

    records_extracted = models.IntegerField(default=0)
    records_transformed = models.IntegerField(default=0)
    records_loaded = models.IntegerField(default=0)

    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    error_message = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.job_name


class ETLLog(models.Model):

    LEVEL_CHOICES = [
        ("INFO", "Info"),
        ("WARNING", "Warning"),
        ("ERROR", "Error"),
    ]

    job = models.ForeignKey(
        ETLJob,
        on_delete=models.CASCADE,
        related_name="logs"
    )

    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES
    )

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.level} - {self.message[:50]}"