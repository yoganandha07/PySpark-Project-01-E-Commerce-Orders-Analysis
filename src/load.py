import os 
from pyspark.sql import DataFrame


def save_report(df: DataFrame, filename: str, output_dir: str = "output"):
    os.makedirs(output_dir, exist_ok=True)
    
    file_path = os.path.join(output_dir, f"{filename}")
    df.write.mode("overwrite").parquet(file_path)
    print(f"Saved: {file_path}")

def save_all_reports(reports: dict[str, DataFrame], output_dir: str = "output"):
    for filename, df in reports.items():
        save_report(df, filename, output_dir)