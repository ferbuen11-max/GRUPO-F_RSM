import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "outputs")
REPORT_FOLDER = os.path.join(BASE_DIR, "reports")

SECRET_KEY = "RSM_STUDIO_PRO_2026"

ALLOWED_EXTENSIONS = {
    "csv",
    "xlsx",
    "xls"
}