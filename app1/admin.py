from django.contrib import admin

from app1.models import school


class school_admin(admin.ModelAdmin):
    list_display=['sch_rid','sch_name']

admin.site.register(school,school_admin)