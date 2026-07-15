import os
import boto3
from dotenv import load_dotenv

# Load the AWS credentials from your .env file
load_dotenv()

AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
REGION = "us-east-1"

# S3 Bucket names MUST be globally unique across all of AWS.
# Change 'bucket name' to something unique to you!
BUCKET_NAME = "lou-air-data-lake-pcl"  # Change this to a unique name

print("Initializing AWS S3 Client...")
s3 = boto3.client(
    's3',
    aws_access_key_id=AWS_ACCESS_KEY,
    aws_secret_access_key=AWS_SECRET_KEY,
    region_name=REGION
)


def upload_directory_to_s3(local_dir, bucket_name):
    # 1. Create the S3 Bucket
    try:
        s3.create_bucket(Bucket=bucket_name)
        print(f"✅ Successfully created S3 Bucket: {bucket_name}")
    except s3.exceptions.BucketAlreadyOwnedByYou:
        print(
            f"✅ Bucket '{bucket_name}' already exists and is owned by you. Proceeding...")
    except Exception as e:
        print(
            f"❌ Error creating bucket. (Did you change 'bucket name' to make the name unique?): {e}")
        return

    print(
        f"🚀 Starting massive data migration from ./{local_dir} to s3://{bucket_name} ...")

    upload_count = 0

    # 2. Walk through all local folders and files
    for root, dirs, files in os.walk(local_dir):
        for file in files:
            # Skip hidden Mac files
            if file == ".DS_Store":
                continue

            local_path = os.path.join(root, file)
            # Create the S3 object key (this preserves your folder structure in S3)
            s3_key = os.path.relpath(local_path, local_dir)

            # 3. Upload the file
            try:
                s3.upload_file(local_path, bucket_name, s3_key)
                upload_count += 1
                if upload_count % 50 == 0:
                    print(f"   ... Uploaded {upload_count} files ...")
            except Exception as e:
                print(f"❌ Failed to upload {file}: {e}")

    print(
        f"🎉 MIGRATION COMPLETE! Total files landed in AWS S3: {upload_count}")


if __name__ == "__main__":
    upload_directory_to_s3("raw_data", BUCKET_NAME)
