import os
from django.core.exceptions import ValidationError

def validate_pdf_file(value):
    """
    Validate that an uploaded file is a valid PDF and does not exceed 10 MB.
    """
    # 1. Extension check
    ext = os.path.splitext(value.name)[1].lower()
    if ext != '.pdf':
        raise ValidationError("Only PDF files (.pdf) are allowed.")

    # 2. File size check (Max 10 MB = 10 * 1024 * 1024 bytes)
    max_size = 10 * 1024 * 1024
    if value.size > max_size:
        raise ValidationError(f"File size exceeds the 10 MB limit (current: {value.size / (1024*1024):.2f} MB).")

    # 3. Magic bytes inspection
    # Read the first 5 bytes to verify standard %PDF- header
    try:
        initial_bytes = value.read(5)
        value.seek(0)  # Reset pointer for subsequent processing
        if initial_bytes != b'%PDF-':
            raise ValidationError("Invalid PDF file structure. The file header does not match standard PDF specifications.")
    except Exception as e:
        # If read fails for any reason, let Django validation handle or raise validation error
        if isinstance(e, ValidationError):
            raise
        raise ValidationError("Unable to inspect file integrity.")


def validate_image_file(value):
    """
    Validate image file extension and size (Max 5 MB).
    """
    ext = os.path.splitext(value.name)[1].lower()
    allowed_extensions = ['.jpg', '.jpeg', '.png', '.webp', '.svg']
    if ext not in allowed_extensions:
        raise ValidationError(f"Unsupported image format '{ext}'. Allowed formats: {', '.join(allowed_extensions)}")

    max_size = 5 * 1024 * 1024
    if value.size > max_size:
        raise ValidationError(f"Image size exceeds 5 MB limit ({value.size / (1024*1024):.2f} MB).")
