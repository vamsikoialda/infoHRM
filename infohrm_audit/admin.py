"""
admin.py
"""

from django.contrib import admin

from infohrm_audit.models import AuditTag, InfoHRMAuditInfo, InfoHRMAuditLog

# Register your models here.

admin.site.register(AuditTag)
