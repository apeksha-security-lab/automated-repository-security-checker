# Automated GitHub Repository Security Checker with Self-Healing and File Integrity Verification

## 1. Introduction

The Automated GitHub Repository Security Checker is a security automation project designed to detect unauthorized file modifications, verify file integrity, and automatically restore modified files using trusted backups.

The project uses OpenSSL for SHA-256 hash generation, Python for integrity checking and self-healing, GitHub Actions for workflow automation, and OpenSSF Allstar for repository security policy checking.

## 2. Problem Statement

GitHub repositories may contain important configuration files and security-related information. Unauthorized modifications or accidental changes can affect repository reliability and security.

Manually checking files and restoring original versions takes time. Therefore, an automated system is required to detect modifications, verify file integrity, and recover trusted files.

## 3. Objectives

- Automatically generate SHA-256 hashes for protected files.
- Detect unauthorized file modifications.
- Verify file integrity using OpenSSL.
- Maintain trusted backup copies.
- Automatically restore modified or missing files.
- Automate security checks using GitHub Actions.
- Check repository security policies using OpenSSF Allstar.

## 4. Tools and Technologies Used

| Tool | Purpose |
|---|---|
| Python | Integrity checking and self-healing |
| OpenSSL | SHA-256 hash generation |
| GitHub | Source code repository |
| GitHub Actions | Workflow automation |
| OpenSSF Allstar | Repository security policy checking |
| PowerShell | Project execution and testing |

## 5. System Architecture

1. Protected files are stored in the protected_files directory.
2. OpenSSL generates SHA-256 hashes.
3. Original hashes are stored in the baseline file.
4. Python compares current file hashes with the baseline.
5. If modifications are detected, the self-healing system checks the trusted backup.
6. If the backup hash matches the trusted baseline, the original file is restored.
7. GitHub Actions automatically executes the security checks.
8. OpenSSF Allstar checks repository security policies.

## 6. Project Folder Structure

```text
automated-repository-security-checker/
│
├── .github/
│   └── workflows/
│       ├── security-check.yml
│
├── security/
│   ├── integrity.py
│   ├── self_healing.py
│   └── security_report.py
│
├── protected_files/
│   ├── config.json
│   └── security.txt
│
├── backup/
│   └── trusted_files/
│       ├── config.json
│       └── security.txt
│
├── hashes/
│   └── baseline.sha256
│
└── README.md
```

## 7. Working Procedure

### Step 1: Hash Generation

OpenSSL generates SHA-256 hashes for protected files. These hashes are stored in the baseline file.

### Step 2: File Integrity Verification

Python compares the current hashes of protected files with the original baseline hashes.

### Step 3: Modification Detection

If a file hash does not match the baseline, the system identifies the file as modified.

### Step 4: Trusted Backup Verification

The system checks whether the backup file matches the original trusted hash.

### Step 5: Self-Healing

If the backup is trusted, Python automatically restores the original file.

### Step 6: Automated Execution

GitHub Actions runs the security workflow automatically when changes are pushed to the main branch or a pull request is created.

### Step 7: Repository Security Policy Checking

OpenSSF Allstar checks repository security policies through its GitHub Actions workflow.

## 8. Testing and Results

The project was tested by intentionally modifying the version number in config.json from 1.0 to 2.0.

The system successfully:

- Detected the unauthorized modification.
- Generated an alert.
- Verified the trusted backup.
- Restored the original file.
- Confirmed that config.json returned to version 1.0.

## 9. Advantages

- Automated file integrity verification.
- Detection of unauthorized modifications.
- Automatic recovery using trusted backups.
- Reduced manual security checking.
- Continuous security workflow execution.
- Repository security policy monitoring.

## 10. Conclusion

The Automated GitHub Repository Security Checker successfully demonstrates automated file integrity verification, unauthorized modification detection, and self-healing using trusted backups.

By integrating OpenSSL, Python, GitHub Actions, and OpenSSF Allstar, the project provides a simple and cost-effective approach to improving GitHub repository security.