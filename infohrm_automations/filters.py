"""
infohrm_automations/filters.py
"""

from infohrm.filters import InfoHRMFilterSet, django_filters
from infohrm_automations.models import MailAutomation


class AutomationFilter(InfoHRMFilterSet):
    """
    AutomationFilter
    """

    search = django_filters.CharFilter(field_name="title", lookup_expr="icontains")

    class Meta:
        model = MailAutomation
        fields = "__all__"
