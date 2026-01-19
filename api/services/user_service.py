from botocore.exceptions import ClientError
import uuid
from config.db import get_table

def create_user(data):
    """Creates a new student."""
    table = get_table()
    user_id = str(uuid.uuid4())
    item = {
        'id': user_id,
        'name': data.get('name'),
        'email': data.get('email'),
        'phone': data.get('phone'),
        'course': data.get('course'),
        'year': data.get('year'),
        'role': data.get('role', 'Student') # Default to Student
    }
    try:
        table.put_item(Item=item)
        return item
    except ClientError as e:
        print(f"Error creating user: {e}")
        return None

def get_users():
    """Retrieves all users."""
    table = get_table()
    try:
        response = table.scan()
        return response.get('Items', [])
    except ClientError as e:
        print(f"Error getting users: {e}")
        return []

def update_user(user_id, data):
    """Updates a student's details."""
    table = get_table()
    update_expression = "set #n = :n, email = :e, phone = :p, course = :c, #y = :y, #r = :r"
    expression_attribute_names = {
        '#n': 'name',
        '#y': 'year',
        '#r': 'role'
    }
    expression_attribute_values = {
        ':n': data.get('name'),
        ':e': data.get('email'),
        ':p': data.get('phone'),
        ':c': data.get('course'),
        ':y': data.get('year'),
        ':r': data.get('role')
    }
    
    try:
        response = table.update_item(
            Key={'id': user_id},
            UpdateExpression=update_expression,
            ExpressionAttributeNames=expression_attribute_names,
            ExpressionAttributeValues=expression_attribute_values,
            ReturnValues="ALL_NEW"
        )
        return response.get('Attributes')
    except ClientError as e:
        print(f"Error updating user: {e}")
        return None

def delete_user(user_id):
    """Deletes a user."""
    table = get_table()
    try:
        table.delete_item(Key={'id': user_id})
        return True
    except ClientError as e:
        print(f"Error deleting user: {e}")
        return False
