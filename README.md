#  AWS S3 Object Storage

<p align="center">
    <img src="screenshots/s3_banner.png" alt="Custom Banner" width="900">
</p>


![AWS](https://img.shields.io/badge/AWS-S3-orange?logo=amazonaws)
![Cloud](https://img.shields.io/badge/Cloud-Storage-blue)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen)
![Python](https://img.shields.io/badge/Python-Automation-blue?logo=python)

---

#  Project Overview

This project demonstrates the implementation of **Amazon S3 (Simple Storage Service)** for secure object storage, bucket management, access control, and static website configuration.

Bucket name:

`chala-s3-demo-bucket`

---

#  Project Objectives

- Create an Amazon S3 bucket
- Configure bucket settings
- Understand Block Public Access
- Disable Block Public Access
- Create a Bucket Policy using JSON
- Upload image objects
- Verify object accessibility
- Enable Static Website Hosting

---

#  Architecture

```text
User Browser
     |
     v
Amazon S3 Endpoint
     |
     v
+-----------------------------+
| chala-s3-demo-bucket        |
| Images                      |
| Bucket Policy               |
| Static Website Config       |
+-----------------------------+
```

#  Repository Structure

```text
aws-s3-object-storage/
│
├── images/
├── scripts/
│   └── upload_to_s3.py
├── .gitignore
├── LICENSE
└── README.md
```

#  Bucket Policy (JSON)

```json
{
  "Version":"2012-10-17",
  "Statement":[
    {
      "Sid":"PublicReadAccess",
      "Effect":"Allow",
      "Principal":"*",
      "Action":"s3:GetObject",
      "Resource":"arn:aws:s3:::chala-s3-demo-bucket/*"
    }
  ]
}
```

#  Python Automation

```python
import boto3

bucket_name="chala-s3-demo-bucket"
file_name="sample-image.png"

s3=boto3.client("s3")
s3.upload_file(file_name,bucket_name,file_name)
print("Upload Successful!")
```


# Implementation Steps


## Step 1 — Create the Bucket

Created an Amazon S3 bucket named:

chala-s3-demo-bucket

This bucket serves as the storage container for uploaded image objects.

<p align="center">
    <img src="screenshots/Bucket.png" alt="Create Bucket" width="900">
</p>


---

## Step 2 — Configure Bucket Settings

Reviewed the default security configuration.

AWS automatically blocks public access to new buckets to prevent accidental data exposure.


<p align="center">
    <img src="screenshots/Bucket_settings.png" alt="Configure Bucket Settings" width="900">
</p>

---

## Step 3 — Disable Block Public Access

To allow selected objects to be publicly accessible, Block Public Access was disabled.

This is required before a bucket policy granting public read access can take effect.


<p align="center">
    <img src="screenshots/disable_block_access.png" alt="Disable Block Public Access" width="900">
</p>

---

## Step 4 — Create Bucket Policy

A JSON bucket policy was created to allow anonymous users to retrieve objects from the bucket.


<p align="center">
    <img src="screenshots/bucket_policy.png" alt="Create Bucket Policy" width="900">
</p>


---

## Step 5 — Upload Image Objects

Image files were uploaded into the bucket.

These objects demonstrate Amazon S3's capability to store and retrieve files over the internet.


<p align="center">
    <img src="screenshots/object_overview.png" alt="Upload Image Objects" width="900">
</p>


---

## Step 6 — Verify Public Object Access

After applying the bucket policy, uploaded objects were successfully accessed directly through a web browser.

This confirms that the policy was correctly configured.


<p align="center">
    <img src="screenshots/object_public_access.png" alt="Public Object Access" width="900">
</p>

---

## Step 7 — Enable Static Website Hosting

Static Website Hosting was enabled from the bucket properties.

This generates an S3 website endpoint capable of serving publicly accessible content.


<p align="center">
    <img src="screenshots/static_website_enable.png" alt="enable Static Website" width="900">
</p>

---

## Step 8 — Confirm Static Website Configuration

The generated endpoint successfully displayed publicly accessible content, confirming that the static website configuration was working correctly.


<p align="center">
    <img src="screenshots/static_web_confirmed.png" alt="Confirm Static Website" width="900">
</p>

---


# 🔐 Security Considerations

- Enable least privilege.
- Enable encryption.
- Enable versioning.
- Monitor with CloudTrail.

# 👨‍💻 Author

**Elochukwu Princewill**

Cloud Computing • Cybersecurity 
