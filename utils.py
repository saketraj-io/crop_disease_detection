"""
utils.py
========
Utility functions for AgriGuard AI.

Covers:
  - Image validation (file type, size, content integrity)
  - Prediction history persistence (CSV read/write)
  - Dashboard aggregation helpers

Author  : Saket Raj
Course  : B.Tech AIML
College : BMS College of Engineering
"""

import os
import io
import csv
import datetime
from pathlib import Path

import pandas as pd
from PIL import Image, UnidentifiedImageError

# ─── Constants ────────────────────────────────────────────────────────────────
HISTORY_FILE   = Path("data/prediction_history.csv")
MAX_FILE_MB    = 10                          # Maximum allowed upload size in MB
ALLOWED_TYPES  = {"jpg", "jpeg", "png"}     # Accepted image extensions
CSV_COLUMNS    = ["Timestamp", "Disease", "Plant", "Confidence (%)", "Healthy"]


# ─── CSV history helpers ───────────────────────────────────────────────────────

def _ensure_history_file():
    """
    Create the data/ directory and CSV file with headers if they don't exist.
    Called automatically before any read/write operation.
    """
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not HISTORY_FILE.exists():
        with open(HISTORY_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
            writer.writeheader()


def save_prediction(disease: str, plant: str, confidence: float, is_healthy: bool):
    """
    Append a single prediction record to the history CSV.

    Parameters
    ----------
    disease    : str   – Disease name (e.g. "Early Blight")
    plant      : str   – Plant name (e.g. "Tomato")
    confidence : float – Confidence percentage (e.g. 97.83)
    is_healthy : bool  – True if the prediction was 'Healthy'
    """
    _ensure_history_file()

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    row = {
        "Timestamp"      : timestamp,
        "Disease"        : disease,
        "Plant"          : plant,
        "Confidence (%)" : round(confidence, 2),
        "Healthy"        : "Yes" if is_healthy else "No",
    }

    with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        writer.writerow(row)


def load_history() -> pd.DataFrame:
    """
    Load the prediction history CSV into a Pandas DataFrame.

    Returns
    -------
    pd.DataFrame
        DataFrame with columns: Timestamp, Disease, Plant, Confidence (%), Healthy.
        Returns an empty DataFrame with correct columns if no history exists.
    """
    _ensure_history_file()

    try:
        df = pd.read_csv(HISTORY_FILE, encoding="utf-8")
        # Ensure all expected columns are present even if CSV is partial/malformed
        for col in CSV_COLUMNS:
            if col not in df.columns:
                df[col] = ""
        return df[CSV_COLUMNS]
    except Exception:
        return pd.DataFrame(columns=CSV_COLUMNS)


# ─── Dashboard aggregation helpers ────────────────────────────────────────────

def get_dashboard_stats(df: pd.DataFrame) -> dict:
    """
    Compute summary statistics from the history DataFrame for the dashboard.

    Parameters
    ----------
    df : pd.DataFrame
        History DataFrame as returned by load_history().

    Returns
    -------
    dict with keys:
      total       – int: total predictions made
      healthy     – int: healthy plant predictions
      diseased    – int: diseased plant predictions
      top_disease – str: most frequently detected disease (or "N/A")
      disease_counts – pd.Series: disease name → count (for bar chart)
    """
    total    = len(df)
    healthy  = int((df["Healthy"] == "Yes").sum()) if total > 0 else 0
    diseased = total - healthy

    if total > 0 and diseased > 0:
        diseased_df    = df[df["Healthy"] == "No"]
        disease_counts = diseased_df["Disease"].value_counts()
        top_disease    = disease_counts.index[0] if len(disease_counts) > 0 else "N/A"
    else:
        disease_counts = pd.Series(dtype=int)
        top_disease    = "N/A"

    return {
        "total"          : total,
        "healthy"        : healthy,
        "diseased"       : diseased,
        "top_disease"    : top_disease,
        "disease_counts" : disease_counts,
    }


# ─── Image validation ─────────────────────────────────────────────────────────

def validate_image(uploaded_file) -> tuple[bool, str]:
    """
    Validate an uploaded image file before passing it to the model.

    Checks performed:
      1. File extension must be in ALLOWED_TYPES
      2. File size must not exceed MAX_FILE_MB
      3. File must be a valid, readable image (PIL verification)

    Parameters
    ----------
    uploaded_file : UploadedFile
        Streamlit uploaded file object.

    Returns
    -------
    (is_valid: bool, message: str)
        is_valid – True if the file passes all checks
        message  – Empty string on success; descriptive error on failure
    """
    # ── Check 1: File extension ─────────────────────────────────────────────
    file_name = uploaded_file.name if hasattr(uploaded_file, "name") else "unknown"
    extension = file_name.rsplit(".", 1)[-1].lower()

    if extension not in ALLOWED_TYPES:
        return False, (
            f"❌ Unsupported file format: **.{extension}**\n\n"
            f"Please upload a **JPG**, **JPEG**, or **PNG** image of a plant leaf."
        )

    # ── Check 2: File size ──────────────────────────────────────────────────
    uploaded_file.seek(0, 2)               # Seek to end to get size
    file_size_bytes = uploaded_file.tell()
    uploaded_file.seek(0)                  # Reset pointer

    if file_size_bytes > MAX_FILE_MB * 1024 * 1024:
        size_mb = file_size_bytes / (1024 * 1024)
        return False, (
            f"❌ File too large: **{size_mb:.1f} MB** (limit: {MAX_FILE_MB} MB)\n\n"
            "Please compress or resize the image before uploading."
        )

    # ── Check 3: Image integrity (PIL verification) ─────────────────────────
    try:
        raw_bytes = uploaded_file.read()
        uploaded_file.seek(0)

        img = Image.open(io.BytesIO(raw_bytes))
        img.verify()                       # Raises if file is corrupted

        # Reopen after verify (verify closes the file handle)
        img = Image.open(io.BytesIO(raw_bytes))
        if img.mode not in ("RGB", "RGBA", "L", "P"):
            return False, (
                "❌ Unsupported colour mode. Please upload a standard colour or "
                "greyscale image."
            )

    except UnidentifiedImageError:
        return False, (
            "❌ The uploaded file does not appear to be a valid image.\n\n"
            "It may be corrupted or disguised with a wrong extension. "
            "Please try a different image."
        )
    except Exception as e:
        return False, f"❌ Image validation error: {e}"

    return True, ""


# ─── Severity badge helper ─────────────────────────────────────────────────────

def severity_color(severity: str) -> str:
    """
    Return an HTML hex colour code for a given severity level.

    Used to colour-code severity badges in the UI.

    Parameters
    ----------
    severity : str – "Low", "Medium", "High", or "None"

    Returns
    -------
    str – hex colour code
    """
    mapping = {
        "Low"    : "#4caf50",   # Green
        "Medium" : "#ff9800",   # Orange
        "High"   : "#f44336",   # Red
        "None"   : "#2196f3",   # Blue (healthy)
        "Unknown": "#9e9e9e",   # Grey
    }
    return mapping.get(severity, "#9e9e9e")


def format_confidence_color(confidence: float) -> str:
    """
    Return a colour for the confidence meter based on the confidence value.

    Parameters
    ----------
    confidence : float – percentage (0–100)

    Returns
    -------
    str – hex colour code
    """
    if confidence >= 80:
        return "#4caf50"   # High confidence → green
    elif confidence >= 50:
        return "#ff9800"   # Medium confidence → orange
    else:
        return "#f44336"   # Low confidence → red
