import boto3

bucket_name='chala-s3-demo-bucket'
file_name='sample-image.png'

s3=boto3.client('s3')
try:
    s3.upload_file(file_name,bucket_name,file_name)
    print('Upload Successful!')
except Exception as e:
    print(e)
