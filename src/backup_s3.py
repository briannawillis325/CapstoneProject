import os
import sqlite3
import tempfile
from pathlib import Path
from datetime import datetime, timezone
import boto3

DB = Path (__file__).resolve ().parent.parent / 'data' / 'processed_data' / 'measles.db'

def backup ():
    if not DB.exists ():
        raise FileNotFoundError (DB)
    bucket = os.environ ['MEASLES_S3_BUCKET']
    timestamp = datetime.now (timezone.utc).strftime ('%Y%m%dT%H%M%SZ')
    key = f'backups/measles-{timestamp}.db'
    with tempfile.TemporaryDirectory () as directory:
        snapshot = Path (directory) / 'measles.db'
        with sqlite3.connect (DB) as source, sqlite3.connect (snapshot) as target:
            source.backup (target)
        boto3.client ('s3').upload_file (str (snapshot), bucket, key,
                                        ExtraArgs = {'ServerSideEncryption': 'AES256'})
    print (f'Backup uploaded: s3://{bucket}/{key}')

if __name__ == '__main__':
    backup ()