from pathlib import Path
import pandas as pd

# 1. Point to the folder containing your extracted SEC files
RAW_DIR = Path("data/raw")

# 2. Load SUBMISSION.tsv into a pandas DataFrame (table)
submission = pd.read_csv(
    RAW_DIR / "SUBMISSION.tsv",
    sep="\t",
    dtype=str,
)

# 3. Print basic data-quality checks
print("=== SUBMISSION ===")
print(f"Rows and columns: {submission.shape}")
print("\nMissing values (nulls) per column:")
print(submission.isna().sum())

dup_sub = submission["ACCESSION_NUMBER"].duplicated().sum()
print(f"\nDuplicate ACCESSION_NUMBERs: {dup_sub}")

RAW_DIR = Path("data/raw") 
coverpage = pd.read_csv(
    RAW_DIR / "COVERPAGE.tsv",
    sep="\t",
    dtype=str,
 ) 
print("=== covarage ===")
print(f"Rows and columns: {coverpage.shape}")
print("\nMissing values (nulls) per column:")
print(coverpage.isna().sum())

dup_sub = coverpage["ACCESSION_NUMBER"].duplicated().sum()
print(f"\nDuplicate ACCESSION_NUMBERs: {dup_sub}")