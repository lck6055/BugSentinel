import zipfile
import os
from django.utils import timezone
from scanner.engine import scan_directory

def run_scan(scan):
    scan.status = "RUNNING"
    scan.started_at = timezone.now()
    scan.save()

    project = scan.project
    zip_path = project.zip_file.path
    extract_path = zip_path.replace(".zip", "")

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_path)

    scan_directory(scan, extract_path)

    scan.status = "COMPLETED"
    scan.completed_at = timezone.now()
    scan.save()