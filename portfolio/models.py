from django.db import models

class Ordered(models.Model):
    order = models.PositiveSmallIntegerField(default=0)
    class Meta:
        abstract = True
        ordering = ["order"]

class Profile(models.Model):
    name = models.CharField(max_length=100, default="Shubham Tembhre")
    headline = models.CharField(max_length=150, default="Full Stack Developer")
    intro = models.TextField()
    bio = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=120, blank=True)
    languages = models.CharField(max_length=200, blank=True)
    photo = models.ImageField(upload_to="profile/", blank=True)
    about_image = models.ImageField(upload_to="profile/", blank=True)
    resume = models.FileField(upload_to="resume/", blank=True)
    linkedin_url = models.URLField(blank=True)
    whatsapp_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    visitors = models.PositiveIntegerField(default=0)
    def __str__(self): return self.name

class Skill(Ordered):
    name = models.CharField(max_length=60)
    icon = models.CharField(max_length=80, help_text="Font Awesome classes, e.g. fa-brands fa-python")
    percent = models.PositiveSmallIntegerField(default=80)
    def __str__(self): return self.name

class Project(Ordered):
    title = models.CharField(max_length=120)
    description = models.TextField()
    thumbnail = models.ImageField(upload_to="projects/", blank=True)
    live_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    tech = models.CharField(max_length=200, blank=True)
    def __str__(self): return self.title

class Education(Ordered):
    degree = models.CharField(max_length=150)
    institute = models.CharField(max_length=150)
    years = models.CharField(max_length=40)
    details = models.TextField(blank=True)
    def __str__(self): return self.degree

class Experience(Ordered):
    role = models.CharField(max_length=120)
    company = models.CharField(max_length=120)
    period = models.CharField(max_length=60)
    details = models.TextField(blank=True)
    def __str__(self): return f"{self.role} @ {self.company}"

class Milestone(Ordered):
    year = models.CharField(max_length=10)
    title = models.CharField(max_length=120)
    def __str__(self): return f"{self.year} {self.title}"

class Certificate(Ordered):
    title = models.CharField(max_length=150)
    issuer = models.CharField(max_length=120)
    year = models.CharField(max_length=10, blank=True)
    image = models.ImageField(upload_to="certs/", blank=True)
    def __str__(self): return self.title

class Service(Ordered):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=80, default="fa-solid fa-code")
    def __str__(self): return self.title

class Testimonial(Ordered):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=120)
    feedback = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5)
    avatar = models.ImageField(upload_to="avatars/", blank=True)
    @property
    def stars(self): return "★" * self.rating + "☆" * (5 - self.rating)
    def __str__(self): return self.name

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["-created_at"]
    def __str__(self): return f"{self.name} ({self.created_at:%d %b %Y})"
