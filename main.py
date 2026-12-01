
import boto3
from botocore.exceptions import ClientError
from pathlib import Path

BUCKET_NAME = "anand-s3-backup-sync-2026"
REGION = "ap-southeast-2"

s3 = boto3.client("s3", region_name=REGION)


def upload_file():
    file_path = Path("backup_data/sample.txt")
    s3_key = file_path.name

    try:
        if not file_path.exists():
            print("File not found:", file_path)
            return

        print("Uploading file to Amazon S3...")

    
        s3.upload_file(
            str(file_path),
            BUCKET_NAME,
            s3_key,
            ExtraArgs={
                "Metadata": {
                "source": "python-backup-utility",
                "project": "cloud-backup"
                }
            }
        )
        print("Upload successful!")
        print("File:", s3_key)
        print("S3 bucket:", BUCKET_NAME)

    except ClientError as error:
        print("AWS Error:", error)

def add_file_tags():
    s3_key = "sample.txt"

    try:
        s3.put_object_tagging(
            Bucket=BUCKET_NAME,
            Key=s3_key,
            Tagging={
                "TagSet": [
                    {"Key": "Project", "Value": "CloudBackup"},
                    {"Key": "Environment", "Value": "Learning"},
                    {"Key": "BackupType", "Value": "Automated"}
                ]
            }
        )

        print("\nTags successfully added!")

        response = s3.get_object_tagging(
            Bucket=BUCKET_NAME,
            Key=s3_key
        )

        print("Object tags:")

        for tag in response["TagSet"]:
            print(f"{tag['Key']}: {tag['Value']}")

    except ClientError as error:
        print("Tagging error:", error)

def generate_download_url():
    s3_key = "sample.txt"

    try:
        url = s3.generate_presigned_url(
            ClientMethod="get_object",
            Params={
                "Bucket": BUCKET_NAME,
                "Key": s3_key
            },
            ExpiresIn=900
        )

        print("\nTemporary download URL:")
        print(url)
        print("\nURL expires in 15 minutes.")

    except ClientError as error:
        print("URL generation error:", error)

def download_file():
    s3_key = "sample.txt"
    download_path = "downloads/downloaded_sample.txt"

    try:
        print("\nDownloading file from Amazon S3...")

        s3.download_file(
            BUCKET_NAME,
            s3_key,
            download_path
        )

        print("Download successful!")
        print("Saved to:", download_path)

    except ClientError as error:
        print("AWS Error:", error)

def sync_files():
    folder = Path("backup_data")

    print("\nStarting file synchronization...")

    for file_path in folder.iterdir():

        if not file_path.is_file():
            continue

        s3_key = file_path.name

        try:
            local_modified = file_path.stat().st_mtime

            try:
                response = s3.head_object(
                    Bucket=BUCKET_NAME,
                    Key=s3_key
                )

                s3_modified = response["LastModified"].timestamp()

                if (
                    file_path.stat().st_size == response["ContentLength"]
                    and local_modified <= s3_modified
                ):
                    print(f"SKIPPED: {s3_key} (No changes)")
                    continue

            except ClientError as error:
                code = error.response["Error"]["Code"]

                if code not in ("404", "NoSuchKey", "NotFound"):
                    raise

            s3.upload_file(
                str(file_path),
                BUCKET_NAME,
                s3_key,
                ExtraArgs={
                    "Metadata": {
                        "source": "python-backup-utility",
                        "project": "cloud-backup"
                    }
                }
            )

            print(f"SYNCED: {s3_key}")

        except ClientError as error:
            print(f"ERROR: {s3_key} - {error}")


def list_bucket_files():
    try:
        response = s3.list_objects_v2(Bucket=BUCKET_NAME)

        print("\nFiles currently stored in S3:")

        if "Contents" in response:
            for obj in response["Contents"]:
                print(f"{obj['Key']} - {obj['Size']} bytes")
        else:
            print("Bucket is empty.")

    except ClientError as error:
        print("AWS Error:", error)


if __name__ == "__main__":
    sync_files()
    list_bucket_files()
    download_file()
    add_file_tags()
    generate_download_url()