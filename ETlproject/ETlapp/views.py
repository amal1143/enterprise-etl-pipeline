from django.shortcuts import render
from .models import ETLJob, ETLLog


def home(request):
    jobs = ETLJob.objects.order_by("-started_at")[:10]

    total_jobs = ETLJob.objects.count()

    successful_jobs = ETLJob.objects.filter(
        status="SUCCESS"
    ).count()

    failed_jobs = ETLJob.objects.filter(
        status="FAILED"
    ).count()

    running_jobs = ETLJob.objects.filter(
        status="RUNNING"
    ).count()

    total_records = sum(
        job.records_loaded
        for job in ETLJob.objects.all()
    )

    context = {
        "jobs": jobs,
        "total_jobs": total_jobs,
        "successful_jobs": successful_jobs,
        "failed_jobs": failed_jobs,
        "running_jobs": running_jobs,
        "total_records": total_records,
    }

    return render(request, "homepage.html", context)


def logs(request):
    log_list = ETLLog.objects.select_related(
        "job"
    ).order_by("-created_at")[:100]

    return render(
        request,
        "logs.html",
        {"logs": log_list}
    )