from django.db import models
from django.conf import settings


class Job(models.Model):
    JOB_TYPE_CHOICES = [
        ('full_time', 'Full Time'),
        ('part_time', 'Part Time'),
        ('contract', 'Contract'),
        ('internship', 'Internship'),
        ('remote', 'Remote'),
    ]

    EXPERIENCE_CHOICES = [
        ('fresher', 'Fresher (0-1 year)'),
        ('junior', 'Junior (1-3 years)'),
        ('mid', 'Mid-level (3-5 years)'),
        ('senior', 'Senior (5+ years)'),
    ]

    recruiter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='posted_jobs')
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=100)
    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES, default='full_time')
    experience = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, default='fresher')
    salary_min = models.PositiveIntegerField(default=0, help_text='in LPA')
    salary_max = models.PositiveIntegerField(default=0, help_text='in LPA')
    qualification = models.CharField(max_length=200)
    skills = models.TextField(help_text='Comma-separated skills e.g. Python, Django, MySQL')
    description = models.TextField()
    vacancies = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deadline = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} at {self.company}"

    def get_skills_list(self):
        return [s.strip() for s in self.skills.split(',') if s.strip()]

    def get_salary_display(self):
        if self.salary_min and self.salary_max:
            return f"₹{self.salary_min}–{self.salary_max} LPA"
        return "Not disclosed"

    def total_applications(self):
        return self.applications.count()
