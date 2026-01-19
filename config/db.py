import boto3
from botocore.exceptions import ClientError
import os
from dotenv import load_dotenv

load_dotenv()
db_resource = os.getenv('DB_RESOURCE')
# Initialize DynamoDB resource
dynamodb = boto3.resource(
    db_resource,
    region_name=os.getenv('AWS_REGION', 'us-east-1'),
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY')
)

TABLE_NAME = os.getenv('TABLE_NAME')
print(f"DEBUG: Using DynamoDB Table: {TABLE_NAME} in Region: {os.getenv('AWS_REGION', 'us-east-1')}")

def get_table():
    return dynamodb.Table(TABLE_NAME)

def create_table_if_not_exists():
    """Creates the Users table if it doesn't exist."""
    try:
        table = dynamodb.create_table(
            TableName=TABLE_NAME,
            KeySchema=[
                {'AttributeName': 'id', 'KeyType': 'HASH'}  # Partition key
            ],
            AttributeDefinitions=[
                {'AttributeName': 'id', 'AttributeType': 'S'}
            ],
            ProvisionedThroughput={
                'ReadCapacityUnits': 5,
                'WriteCapacityUnits': 5
            }
        )
        print(f"Creating table {TABLE_NAME}...")
        table.wait_until_exists()
        print(f"Table {TABLE_NAME} created.")
        return table
    except ClientError as e:
        if e.response['Error']['Code'] == 'ResourceInUseException':
            print(f"Table {TABLE_NAME} already exists.")
            return dynamodb.Table(TABLE_NAME)
        else:
            print(f"Error creating table: {e}")
            raise
