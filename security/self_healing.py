
import os
import shutil
import subprocess

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PROTECTED_DIR = os.path.join(PROJECT_DIR, "protected_files")
BACKUP_DIR = os.path.join(PROJECT_DIR, "backup", "trusted_files")
BASELINE_FILE = os.path.join(PROJECT_DIR, "hashes", "baseline.sha256")


def generate_hash(file_path):
    result = subprocess.run(
        ["openssl", "dgst", "-sha256", file_path],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("OpenSSL error:", result.stderr)
        return None

    return result.stdout.strip().split("= ")[-1]


def self_heal():

    if not os.path.exists(BASELINE_FILE):
        print("[ERROR] Baseline file not found!")
        return

    with open(BASELINE_FILE, "r") as file:
        for line in file:

            filename, original_hash = line.strip().split("|", 1)

            if os.path.basename(filename) != filename:
                print("[ERROR] Invalid filename:", filename)
                continue

            protected_file = os.path.join(PROTECTED_DIR, filename)
            backup_file = os.path.join(BACKUP_DIR, filename)

            if os.path.exists(protected_file):
                current_hash = generate_hash(protected_file)
            else:
                current_hash = None

            if current_hash == original_hash:
                print("[SAFE]", filename)

            else:
                print("[ALERT] Problem detected:", filename)

                if not os.path.exists(backup_file):
                    print("[FAILED] Trusted backup missing:", filename)
                    continue

                backup_hash = generate_hash(backup_file)

                if backup_hash != original_hash:
                    print("[FAILED] Backup is not trusted:", filename)
                    continue

                os.makedirs(PROTECTED_DIR, exist_ok=True)
                shutil.copy2(backup_file, protected_file)

                restored_hash = generate_hash(protected_file)

                if restored_hash == original_hash:
                    print("[HEALED] Original file restored:", filename)
                else:
                    print("[FAILED] Restoration verification failed:", filename)


if __name__ == "__main__":
    print("\n===== SELF-HEALING SYSTEM =====")
    self_heal()
    print("\n===== RECOVERY CHECK COMPLETED =====")
