from django.contrib import admin
from . import models as m

for model in (m.Profile, m.Skill, m.Project, m.Education, m.Experience,
              m.Milestone, m.Certificate, m.Service, m.Testimonial):
    admin.site.register(model)

@admin.register(m.ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "created_at")
    readonly_fields = ("created_at",)
    search_fields = ("name", "email", "message")
