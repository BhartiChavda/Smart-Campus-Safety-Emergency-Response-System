import os
import mimetypes
import re
from django.core.exceptions import ValidationError

def validate_phone_number(value):
    """
    Validates standard international/national phone number format.
    """
    pattern = r'^\+?1?\d{9,15}$'
    if not re.match(pattern, str(value)):
        raise ValidationError("Invalid phone number format. Use international format e.g., +1234567890.")

def validate_file_upload(file):
    """
    Validates uploaded file size, extension, and MIME type.
    Maximum allowed size: 20MB.
    Allowed: Images, Videos, Documents.
    """
    # Max size: 20MB
    max_size = 20 * 1024 * 1024
    if file.size > max_size:
        raise ValidationError("File size exceeds the maximum limit of 20MB.")
        
    allowed_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.mp4', '.mov', '.pdf', '.doc', '.docx']
    ext = os.path.splitext(file.name)[1].lower()
    if ext not in allowed_extensions:
        raise ValidationError(f"File extension '{ext}' is not supported. Supported extensions: {', '.join(allowed_extensions)}")
        
    # Check mime type
    mime_type, _ = mimetypes.guess_type(file.name)
    allowed_mime_types = [
        'image/jpeg', 'image/png', 'image/gif', 
        'video/mp4', 'video/quicktime',
        'application/pdf', 'application/msword', 
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
    ]
    if mime_type and mime_type not in allowed_mime_types:
        raise ValidationError(f"MIME type '{mime_type}' is not allowed.")

def validate_latitude(value):
    """
    Validates latitude coordinates.
    """
    if value is not None:
        try:
            val = float(value)
            if val < -90.0 or val > 90.0:
                raise ValidationError("Latitude must be between -90 and 90 degrees.")
        except (ValueError, TypeError):
            raise ValidationError("Latitude must be a valid float.")

def validate_longitude(value):
    """
    Validates longitude coordinates.
    """
    if value is not None:
        try:
            val = float(value)
            if val < -180.0 or val > 180.0:
                raise ValidationError("Longitude must be between -180 and 180 degrees.")
        except (ValueError, TypeError):
            raise ValidationError("Longitude must be a valid float.")
