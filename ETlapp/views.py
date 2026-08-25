from django.shortcuts import render


def home(request):
    jobs = [
        {
            "name": "Customer ETL",
            "source": "Stripe",
            "status": "SUCCESS",
            "extracted": 1250,
            "transformed": 1250,
            "loaded": 1250,
        },
        {
            "name": "Customer ETL",
            "source": "Stripe",
            "status": "SUCCESS",
            "extracted": 980,
            "transformed": 980,
            "loaded": 980,
        },
        {
            "name": "Customer ETL",
            "source": "Stripe",
            "status": "FAILED",
            "extracted": 500,
            "transformed": 500,
            "loaded": 0,
        },
    ]

    return render(request, "homepage.html", {
        "jobs": jobs,
        "total_jobs": 3,
        "successful_jobs": 2,
        "failed_jobs": 1,
        "total_records": 2230,
    })


def logs(request):
    logs = [
        {
            "job": "Customer ETL",
            "level": "SUCCESS",
            "message": "Customer records loaded successfully.",
            "created_at": "2026-08-25 10:31",
        },
        {
            "job": "Customer ETL",
            "level": "INFO",
            "message": "Data extraction completed.",
            "created_at": "2026-08-25 10:30",
        },
        {
            "job": "Customer ETL",
            "level": "ERROR",
            "message": "Previous ETL job failed.",
            "created_at": "2026-08-24 18:21",
        },
    ]

    return render(request, "logs.html", {"logs": logs})