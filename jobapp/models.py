from django.db import models

class ChoiceInfo(models.Model):
    heading = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='choice_images/')  # Requires MEDIA setup

    def __str__(self):
        return self.heading

from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=100)
    type = models.CharField(max_length=50)  # e.g. Full-Time / Part-Time / Contract
    tags = models.JSONField(default=list)   # store tags as an array

    def __str__(self):
        return self.title

# jobapp/models.py
from django.db import models

class Joblistingcard(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=100)
    type = models.CharField(max_length=50)
    tags = models.JSONField(default=list)  # stores list like ["React", "Django"]

    def __str__(self):
        return self.title

# jobapp/models.py

from django.db import models

class MainSection(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=100)
    experience = models.CharField(max_length=50)
    skills = models.CharField(max_length=300)

    def __str__(self):
        return self.title


# jobapp/models.py
from django.db import models

class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email

# jobsbycompanies
from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='company_logos/', null=True, blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1)
    reviews = models.CharField(max_length=20)
    desc = models.TextField()

    def __str__(self):
        return self.name

#appliedjobcard

class AppliedJobscard(models.Model):
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    rating = models.FloatField(null=True, blank=True)
    reviews = models.IntegerField(null=True, blank=True)

    type = models.CharField(max_length=100)  # Full-time / Part-time / Internship
    salary = models.CharField(max_length=100)
    experience = models.CharField(max_length=100)
    location = models.CharField(max_length=255)

    posted = models.CharField(max_length=100)
    openings = models.IntegerField()
    applicants = models.IntegerField()

    tags = models.JSONField(default=list)  # ["Remote", "Urgent", "UI/UX"]

    appliedDate = models.CharField(max_length=100)

    status_type = models.CharField(max_length=50)   # ex: "approved"
    status_text = models.CharField(max_length=100)  # ex: "Approved"

    def __str__(self):
        return f"{self.title} - {self.company}"

#companies tab
class JCompany(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='company_logos/')
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    reviews = models.CharField(max_length=20)
    desc = models.TextField()

    def __str__(self):
        return self.name

#mainsections
class JMainSection(models.Model):
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    skills = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    experience = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return self.title

#jobsbycompany
class JobsByCompany(models.Model):
    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to="company_logos/")
    rating = models.FloatField()
    reviews = models.CharField(max_length=50)
    desc = models.TextField()

    class Meta:
        db_table = "jobsbycompany"

    def __str__(self):
        return self.name

    
#jobstab/jobseeker
class Jobstab(models.Model):
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    experience = models.CharField(max_length=50)
    skills = models.TextField()
    salary = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField()
    posted_on = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title


#savedjabs,appliedjobs
from django.db import models
from django.contrib.auth.models import User

class SAJob(models.Model):
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    rating = models.CharField(max_length=10, blank=True, null=True)
    reviews = models.CharField(max_length=50, blank=True, null=True)
    type = models.CharField(max_length=255)
    salary = models.CharField(max_length=100)
    experience = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    posted = models.CharField(max_length=50)
    openings = models.IntegerField(default=1)
    applicants = models.IntegerField(default=0)
    tags = models.JSONField(default=list)

    def __str__(self):
        return self.title


class SavedJob(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    saved_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} saved {self.job.title}"


class AppliedJobs(models.Model):
    STATUS_CHOICES = [
        ("progress", "Hiring in Progress"),
        ("reviewing", "Reviewing Applications"),
        ("done", "Hiring Done"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    applied_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="progress")

    def __str__(self):
        return f"{self.user.username} applied {self.job.title}"


#opportunities
class Opportunity(models.Model):
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    job_type = models.CharField(max_length=255)
    salary = models.CharField(max_length=255)
    experience = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    tags = models.JSONField(default=list)   # ["Internship", "Full-Time"]
    posted = models.CharField(max_length=255)
    openings = models.IntegerField(default=1)
    applicants = models.IntegerField(default=0)
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)

    def __str__(self):
        return self.title


#opportunitycard

class OpportunitiesCard(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    type = models.CharField(max_length=100)
    salary = models.CharField(max_length=200)
    experience = models.CharField(max_length=100)
    posted = models.CharField(max_length=50)
    openings = models.IntegerField(default=1)
    applicants = models.IntegerField(default=0)

    logo = models.ImageField(upload_to='opportunity_logos/', blank=True, null=True)

    # for tags array
    tags = models.JSONField(default=list)

    def __str__(self):
        return self.title

#opportunityoverview
class OpportunityOverview(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    rating = models.FloatField(default=0)
    reviews = models.IntegerField(default=0)

    duration = models.CharField(max_length=100)
    salary = models.CharField(max_length=100)
    experience = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    job_type = models.CharField(max_length=100)
    posted = models.CharField(max_length=100)
    openings = models.IntegerField(default=1)
    applicants = models.IntegerField(default=0)

    description = models.TextField()
    company_overview = models.TextField()
    responsibilities = models.TextField()

    key_skills = models.JSONField(default=list)
    similar_jobs = models.JSONField(default=list)

    def __str__(self):
        return self.title



#savedjobscard
class SavedJobsCard(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    rating = models.FloatField(default=0)
    reviews = models.IntegerField(default=0)

    type = models.CharField(max_length=100)
    salary = models.CharField(max_length=100)
    experience = models.CharField(max_length=100)
    location = models.CharField(max_length=200)

    posted = models.CharField(max_length=100)
    openings = models.IntegerField(default=1)
    applicants = models.IntegerField(default=0)

    tags = models.JSONField(default=list)  # ["Full Time", "Remote"]

    savedDate = models.CharField(max_length=100)

    def __str__(self):
        return self.title


#employer signup
class Employer(models.Model):
    companyname = models.CharField(max_length=200)
    username = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=200)
    phone = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.companyname


#myprofile
from django.contrib.auth.models import User

class JobseekerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="jobseeker_profile")
    full_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    location = models.CharField(max_length=200)
    bio = models.TextField(null=True, blank=True)

    # Education
    highest_education = models.CharField(max_length=200, null=True, blank=True)
    passing_year = models.CharField(max_length=10, null=True, blank=True)

    # Career
    experience = models.CharField(max_length=50, null=True, blank=True)
    skills = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.user.username

#notifiication
from django.contrib.auth.models import User

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notifications")
    text = models.TextField()
    time = models.DateTimeField(auto_now_add=True)
    is_new = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username} - {self.text[:20]}"


#employer login/jobseeker
class Employerlogin(models.Model):
    email = models.EmailField()
    password = models.CharField(max_length=200)


#employer forgetpassword
from django.db import models
from django.contrib.auth.models import User

class PasswordResetToken(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    token = models.CharField(max_length=200, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.token}"


