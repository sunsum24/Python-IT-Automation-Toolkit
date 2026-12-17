import os
import shutil
import csv
import platform
import psutil
from datetime import datetime

# ==========================================
# MODULE 1: Automated File Organizer
# ==========================================
def organize_files(folder_path):
    print(f"\n[*] Organizing files in: {folder_path}")
    categories = {
        "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
        "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
        "Scripts": [".py", ".sh", ".ps1", ".js", ".html"],
        "Data": [".csv", ".json", ".xml", ".sql"]
    }

    if not os.path.exists(folder_path):
        print(f"[-] Error: Folder '{folder_path}' does not exist.")
        return

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            ext = os.path.splitext(filename)[1].lower()
            moved = False
            for category, extensions in categories.items():
                if ext in extensions:
                    target_dir = os.path.join(folder_path, category)
                    os.makedirs(target_dir, exist_ok=True)
                    shutil.move(file_path, os.path.join(target_dir, filename))
                    print(f"  [+] Moved {filename} -> {category}/")
                    moved = True
                    break
            if not moved:
                other_dir = os.path.join(folder_path, "Other")
                os.makedirs(other_dir, exist_ok=True)
                shutil.move(file_path, os.path.join(other_dir, filename))
                print(f"  [+] Moved {filename} -> Other/")


# ==========================================
# MODULE 2: System & Resource Report Generator
# ==========================================
def generate_system_report(output_file="system_report.txt"):
    print("\n[*] Generating System Health Report...")
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage('/')

    report = [
        "=========================================",
        " IT SYSTEM HEALTH & AUTOMATION REPORT",
        f" Generated: {now}",
        "=========================================\n",
        f"OS: {platform.system()} {platform.release()}",
        f"Hostname: {platform.node()}",
        f"CPU Usage: {cpu}%",
        f"Memory Usage: {mem.percent}% ({mem.used // (1024**3)}GB / {mem.total // (1024**3)}GB)",
        f"Disk Usage: {disk.percent}% ({disk.used // (1024**3)}GB / {disk.total // (1024**3)}GB)",
        "\n--- Top 5 Memory-Consuming Processes ---"
    ]

    procs = []
    for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
        try:
            procs.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    procs = sorted(procs, key=lambda x: x['memory_percent'] or 0, reverse=True)[:5]
    for p in procs:
        mem_pct = p['memory_percent'] or 0
        report.append(f"  PID: {p['pid']} | Name: {p['name']} | RAM: {mem_pct:.2f}%")

    with open(output_file, "w") as f:
        f.write("\n".join(report))
    print(f"[+] Report saved successfully to: {output_file}")


# ==========================================
# MODULE 3: CSV / Spreadsheet Report Processor
# ==========================================
def process_csv(input_csv, output_report="processed_summary.csv"):
    print(f"\n[*] Processing spreadsheet: {input_csv}")
    if not os.path.exists(input_csv):
        print(f"[-] Error: File '{input_csv}' not found.")
        return

    try:
        with open(input_csv, mode='r', newline='', encoding='utf-8') as infile:
            reader = csv.DictReader(infile)
            rows = list(reader)
            
            if not rows:
                print("[-] CSV is empty.")
                return

            headers = list(rows[0].keys())
            print(f"[+] Loaded {len(rows)} rows with columns: {headers}")

            # Example business automation: clean whitespace and add a processed timestamp
            now = datetime.now().strftime("%Y-%m-%d")
            cleaned_rows = []
            for row in rows:
                cleaned = {k.strip(): v.strip() if isinstance(v, str) else v for k, v in row.items()}
                cleaned["Processed_Date"] = now
                cleaned["Status"] = "Verified"
                cleaned_rows.append(cleaned)

            new_headers = headers + ["Processed_Date", "Status"]
            with open(output_report, mode='w', newline='', encoding='utf-8') as outfile:
                writer = csv.DictWriter(outfile, fieldnames=new_headers)
                writer.writeheader()
                writer.writerows(cleaned_rows)

            print(f"[+] Processed CSV saved to: {output_report}")

    except Exception as e:
        print(f"[-] Error processing CSV: {e}")


if __name__ == "__main__":
    print("=========================================")
    print(" PYTHON IT AUTOMATION & REPORTING TOOLKIT")
    print("=========================================")
    print("Select a module to run:")
    print("  1. Organize Files in a Folder")
    print("  2. Generate System Health Report")
    print("  3. Process a CSV Spreadsheet")
    
    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        folder = input("Enter folder path to organize: ").strip()
        organize_files(folder)
    elif choice == "2":
        generate_system_report()
    elif choice == "3":
        csv_path = input("Enter path to input CSV file: ").strip()
        process_csv(csv_path)
    else:
        print("[-] Invalid choice.")
