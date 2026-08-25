"""
Bridges the standalone etl/ pipeline to the Django dashboard.

This is the missing link in the original project: etl/main.py ran the
pipeline but never wrote anything to ETLJob / ETLLog, so the dashboard
always showed "No ETL jobs yet." Running the pipeline through this
management command instead makes each run show up on the dashboard
with real extracted/transformed/loaded counts and log lines.

Usage:
    python manage.py run_etl
    python manage.py run_etl --job-name "Nightly Stripe Sync"
"""

from django.core.management.base import BaseCommand
from django.utils import timezone

from ETlapp.models import ETLJob, ETLLog
from etl.main import run_pipeline


class Command(BaseCommand):
    help = "Run the Stripe customer ETL pipeline and record the result for the dashboard."

    def add_arguments(self, parser):
        parser.add_argument(
            "--job-name",
            default="Stripe Customer Sync",
            help="Label shown for this run on the dashboard.",
        )

    def handle(self, *args, **options):
        job_name = options["job_name"]

        job = ETLJob.objects.create(
            job_name=job_name,
            source="stripe",
            status="RUNNING",
        )
        ETLLog.objects.create(job=job, level="INFO", message="ETL job started.")
        self.stdout.write(self.style.NOTICE(f"Started job #{job.id}: {job_name}"))

        try:
            summary = run_pipeline()

            job.status = "SUCCESS"
            job.records_extracted = summary["extracted"]
            job.records_transformed = summary["transformed"]
            job.records_loaded = summary["loaded"]
            job.completed_at = timezone.now()
            job.save()

            ETLLog.objects.create(
                job=job,
                level="INFO",
                message=(
                    f"Extracted {summary['extracted']}, "
                    f"validated {summary['valid']} "
                    f"(rejected {summary['rejected']}), "
                    f"loaded {summary['loaded']} records."
                ),
            )
            if summary["rejected"]:
                ETLLog.objects.create(
                    job=job,
                    level="WARNING",
                    message=f"{summary['rejected']} record(s) failed validation and were skipped.",
                )

            self.stdout.write(self.style.SUCCESS(f"Job #{job.id} completed: {summary}"))

        except Exception as exc:
            job.status = "FAILED"
            job.completed_at = timezone.now()
            job.error_message = str(exc)
            job.save()

            ETLLog.objects.create(job=job, level="ERROR", message=str(exc))

            self.stderr.write(self.style.ERROR(f"Job #{job.id} failed: {exc}"))
            raise
