from django.db import models
from django.urls import reverse
from django_ckeditor_5.fields import CKEditor5Field

from core.models import OrderableModel, PublishableModel, SEOModel, TimeStampedModel


class JobPosting(TimeStampedModel, OrderableModel, PublishableModel, SEOModel):
    EMPLOYMENT_FULL_TIME = "full_time"
    EMPLOYMENT_PART_TIME = "part_time"
    EMPLOYMENT_CONTRACT = "contract"
    EMPLOYMENT_INTERNSHIP = "internship"
    EMPLOYMENT_CHOICES = [
        (EMPLOYMENT_FULL_TIME, "Full-Time"),
        (EMPLOYMENT_PART_TIME, "Part-Time"),
        (EMPLOYMENT_CONTRACT, "Contract"),
        (EMPLOYMENT_INTERNSHIP, "Internship"),
    ]

    title = models.CharField(max_length=150)
    department = models.CharField(max_length=100, blank=True)
    location = models.CharField(max_length=150, default="Zaria, Kaduna State, Nigeria")
    employment_type = models.CharField(max_length=20, choices=EMPLOYMENT_CHOICES, default=EMPLOYMENT_FULL_TIME)
    description = CKEditor5Field(help_text="Role overview shown on the job's detail page.")
    requirements = CKEditor5Field(blank=True, help_text="Qualifications/requirements for this role.")
    posted_date = models.DateField(auto_now_add=True)
    closing_date = models.DateField(blank=True, null=True)

    class Meta(OrderableModel.Meta):
        verbose_name = "Job Posting"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("careers:job_detail", kwargs={"slug": self.slug})
