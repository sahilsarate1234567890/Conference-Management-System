from django.contrib import admin
from .models import Attendee, Speaker, Session, Material, Feedback
admin.site.register(Session)
admin.site.site_header = "Conference Management System"
admin.site.register(Attendee)
admin.site.register(Speaker)