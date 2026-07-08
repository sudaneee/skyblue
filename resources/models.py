from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models

from core.models import OrderableModel, PublishableModel, TimeStampedModel

ALLOWED_RESOURCE_EXTENSIONS = ["pdf", "doc", "docx", "xls", "xlsx", "ppt", "pptx", "zip"]
MAX_RESOURCE_FILE_SIZE = 20 * 1024 * 1024  # 20 MB


def validate_resource_file_size(value):
    if value.size > MAX_RESOURCE_FILE_SIZE:
        raise ValidationError("File must be smaller than 20MB.")


class Resource(TimeStampedModel, OrderableModel, PublishableModel):
    title = models.CharField(max_length=150)
    category = models.CharField(
        max_length=100, blank=True,
        help_text="e.g. 'Whitepaper', 'Brochure', 'Case Study'.",
    )
    description = models.TextField(blank=True)
    file = models.FileField(
        upload_to="resources/",
        validators=[
            FileExtensionValidator(allowed_extensions=ALLOWED_RESOURCE_EXTENSIONS),
            validate_resource_file_size,
        ],
        help_text="Allowed types: PDF, Word, Excel, PowerPoint, ZIP. Max 20MB.",
    )
    thumbnail = models.ImageField(upload_to="resources/thumbnails/", blank=True, null=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Resource"

    def __str__(self):
        return self.title
