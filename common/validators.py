from django.core.validators import FileExtensionValidator

image_validator = FileExtensionValidator(
    allowed_extensions=['jpg', 'jpeg', 'png', 'webp']
)