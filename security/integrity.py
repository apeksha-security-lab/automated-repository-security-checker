
import os
import subprocess

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PROTECTED_DIR = os.path.join(PROJECT_DIR, "protected_files")
HASH_DIR = os.path.join(PROJECT_DIR, "hashes")
BASELINE_FILE = os.path.join(HASH_DIR, "baseline.sha256")


def generate_hash(file_path):
    result = subprocess.run(
        ["openssl", "dgst", "-sha256", file_path],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("OpenSSL Error:", result.stderr)
        return None

    return result.stdout.strip().split("= ")[-1]


def create_baseline():
    os.makedirs(HASH_DIR, exist_ok=True)

    with open(BASELINE_FILE, "w") as baseline:
        for filename in os.listdir(PROTECTED_DIR):
            file_path = os.path.join(PROTECTED_DIR, filename)

            if os.path.isfile(file_path):
                file_hash = generate_hash(file_path)

                if file_hash:
                    baseline.write(filename + "|" + file_hash + "\n")
                    print(filename, "hash generated successfully")

    print("\nOriginal hash baseline created!")


def verify_files():
    if not os.path.exists(BASELINE_FILE):
        print("Baseline not found. Create baseline first.")
        return

    with open(BASELINE_FILE, "r") as baseline:
        for line in baseline:
            filename, original_hash = line.strip().split("|", 1)

            file_path = os.path.join(PROTECTED_DIR, filename)

            if not os.path.exists(file_path):
                print("[MISSING]", filename)
                continue

            current_hash = generate_hash(file_path)

            if current_hash == original_hash:
                print("[SAFE]", filename)
            else:
                print("[MODIFIED]", filename)


while True:
    print("\n===== FILE INTEGRITY CHECKER =====")
    print("1. Create Original Hash Baseline")
    print("2. Verify File Integrity")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_baseline()
    elif choice == "2":
        verify_files()
    elif choice == "3":
        break
    else:
        print("Invalid choice")
