# Automated Cloud Storage Backup & Sync Utility

A Python-based cloud storage backup and synchronization utility built using **Amazon S3 and Boto3**.

This project automates uploading local files to Amazon S3, identifying new and modified files, downloading stored files, and managing object metadata and tags. It also demonstrates controlled public and private access and temporary pre-signed download URLs.

## Project Overview

The utility connects a local computer to Amazon S3 using Python and the Boto3 SDK.

### Key Features

- Upload local files to Amazon S3.
- List objects stored in an S3 bucket.
- Download files from S3.
- Synchronize local files with cloud storage.
- Detect new, modified, and unchanged files using timestamps and file sizes.
- Add custom object metadata and tags.
- Configure private and public object access.
- Generate temporary pre-signed download URLs.

## Technologies Used

- Python
- Boto3
- Amazon Simple Storage Service (Amazon S3)
- AWS CLI
- AWS Identity and Access Management (IAM)

## Project Structure

```text
S3-Backup-Sync/
│
├── backup_data/
│   └── sample.txt
│
├── public/
│   └── public-demo.txt
│
├── downloads/
│   └── .gitkeep
│
├── screenshots/
│   ├── 01-s3-bucket-objects.png
│   ├── 02-sync-success.png
│   ├── 03-sync-skipped-presigned-url.png
│   ├── 04a-object-metadata.png
│   ├── 04b-object-tags.png
│   ├── 05a-public-access.png
│   ├── 05b-private-access-denied.png
│   └── 05c-bucket-policy.png
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## AWS Configuration

### 1. Create an Amazon S3 Bucket

Create an Amazon S3 general-purpose bucket in your AWS account.

Configuration used during development:

- Bucket name: `anand-s3-backup-sync-2026`
- AWS Region: `ap-southeast-2` (Asia Pacific – Sydney)
- Default encryption: Amazon S3 managed encryption (SSE-S3)
- Object ownership: Bucket owner enforced

If using another bucket, update the configuration in `main.py`.

### 2. Configure IAM Permissions

Create an IAM user for the backup utility and provide the required S3 permissions.

The IAM policy used during development:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ListProjectBucket",
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket"
      ],
      "Resource": "arn:aws:s3:::anand-s3-backup-sync-2026"
    },
    {
      "Sid": "ManageProjectObjects",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:PutObjectTagging",
        "s3:GetObjectTagging"
      ],
      "Resource": "arn:aws:s3:::anand-s3-backup-sync-2026/*"
    }
  ]
}
```

If you use a different bucket, update the resource ARNs accordingly.

### 3. Configure AWS CLI

Install AWS CLI and configure your own AWS credentials.

Run:

```bash
aws configure
```

Enter your own:

- AWS Access Key ID
- AWS Secret Access Key
- Default region: `ap-southeast-2`
- Output format: `json`

Never upload AWS credentials or secret keys to GitHub.

## Installation

### 1. Clone the Repository

After the GitHub repository is published, clone it using:

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/S3-Backup-Sync.git
cd S3-Backup-Sync
```

Replace the placeholder with the actual repository URL.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration

Open `main.py` and update the following values with your own S3 bucket name and AWS region:

```python
BUCKET_NAME = "your-s3-bucket-name"
REGION = "your-aws-region"
```

Place the files you want to back up inside:

```text
backup_data/
```

The separate public demonstration file is stored inside:

```text
public/
```

## Features and Implementation

### 1. File Upload

Uses Boto3's S3 upload functionality to transfer local files to Amazon S3.

Uploaded objects include custom metadata.

### 2. List Objects

Lists the files currently stored in the configured S3 bucket using `list_objects_v2`.

### 3. File Download

Downloads an object from Amazon S3 into the local `downloads/` directory using Boto3's `download_file()` function.

### 4. File Synchronization

The synchronization function compares local file modification timestamps and file sizes with the corresponding S3 objects.

It performs the following operations:

- **New file:** Uploads the file to S3.
- **Modified file:** Uploads the updated file.
- **Unchanged file:** Skips the upload.

Example output when a file is uploaded:

```text
Starting file synchronization...

SYNCED: sample.txt
```

Example output when a file is unchanged:

```text
Starting file synchronization...

SKIPPED: sample.txt (No changes)
```

### 5. Metadata and Object Tagging

Custom metadata is added to uploaded objects:

| Metadata Key | Value |
|---|---|
| project | cloud-backup |
| source | python-backup-utility |

Three S3 object tags are also applied:

| Tag Key | Value |
|---|---|
| Project | CloudBackup |
| Environment | Learning |
| BackupType | Automated |

### 6. Private and Public Access

The project demonstrates controlled access to S3 objects.

Backup objects remain private by default.

Public read access is configured only for objects inside the `public/` prefix using an S3 bucket policy.

The policy used during development:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicReadOnlyForPublicFolder",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::anand-s3-backup-sync-2026/public/*"
    }
  ]
}
```

This policy allows public read access only to objects under `public/`. It does not grant public access to private backup objects.

### 7. Pre-Signed URLs

The utility generates temporary download URLs using Amazon S3's pre-signed URL functionality.

The URL is configured to expire after **15 minutes (900 seconds)**.

Anyone possessing a valid URL can download the specified object until the URL expires.

Active pre-signed URLs must not be published or shared publicly.

## Running the Utility

After configuring AWS credentials, the S3 bucket, and the region, activate the virtual environment and execute:

```bash
python main.py
```

The main program performs:

1. File synchronization.
2. S3 object listing.
3. File download.
4. Object tagging and tag verification.
5. Temporary pre-signed URL generation.

## Testing and Verification

The following operations were tested using a real Amazon S3 bucket:

| Test | Result |
|---|---|
| Upload local files to S3 | Successful |
| List S3 objects | Successful |
| Download an S3 object | Successful |
| Detect modified files | Successful |
| Skip unchanged files | Successful |
| Add custom object metadata | Verified |
| Apply three object tags | Verified |
| Access public demonstration object | Successful |
| Access private backup object without permission | AccessDenied |
| Generate temporary pre-signed URL | Successful |
| Download using pre-signed URL | Verified |

## Project Screenshots

### 1. Amazon S3 Bucket Objects

![S3 bucket objects](screenshots/01-s3-bucket-objects.png)

### 2. Successful File Synchronization

![Synchronization success](screenshots/02-sync-success.png)

### 3. Unchanged File Detection and Pre-Signed URL

![Synchronization skipped and pre-signed URL](screenshots/03-sync-skipped-presigned-url.png)

### 4. Object Metadata and Tags

**Custom metadata verification**

![Object metadata](screenshots/04a-object-metadata.png)

**S3 object tags**

![Object tags](screenshots/04b-object-tags.png)

### 5. Public and Private Access

**Public object access**

![Public object access](screenshots/05a-public-access.png)

**Private object access denied**

![Private object access](screenshots/05b-private-access-denied.png)

**S3 bucket policy**

![S3 bucket policy](screenshots/05c-bucket-policy.png)

### 6. Download Verification

![Downloaded file](screenshots/06-download-verification.png)

## Security Considerations

- AWS credentials are configured locally using AWS CLI.
- AWS access keys and secret keys must never be committed to GitHub.
- The `.gitignore` file excludes virtual environments, Python cache files, and local credential-related files.
- S3 backup objects remain private by default.
- Public read access is restricted to the `public/` prefix.
- Pre-signed URLs provide temporary access and must not be published while active.
- The project uses a dedicated IAM user with limited S3 permissions.

## Conclusion

The Automated Cloud Storage Backup & Sync Utility demonstrates how Python, Boto3, and Amazon S3 can be used to automate cloud file backup and synchronization.

The project implements file uploading, listing, downloading, timestamp-based synchronization, object metadata and tagging, controlled public/private access, and temporary pre-signed URLs.

It provides practical experience with cloud storage, AWS IAM permissions, Python automation, and secure cloud resource management.
