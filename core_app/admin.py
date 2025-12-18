from django.contrib import admin
from django.urls import path
from django.utils.html import format_html
from .models import User, Attendance



# Custom actions for Attendance
@admin.action(description="Mark selected attendance as Present")
def mark_present(modeladmin, request, queryset):
    queryset.update(status="Present")

@admin.action(description="Mark selected attendance as Absent")
def mark_absent(modeladmin, request, queryset):
    queryset.update(status="Absent")


# Inline Attendance in User Admin
class AttendanceInline(admin.TabularInline):
    model = Attendance
    extra = 0
    readonly_fields = ('date', 'time', 'status')
    can_delete = False
    show_change_link = True


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('userid', 'name', 'registered_date', 'total_attendance')
    search_fields = ('userid', 'name')
    ordering = ('registered_date',)
    list_per_page = 20
    date_hierarchy = 'registered_date'
    inlines = [AttendanceInline]

    # Custom Column: Total Attendance
    def total_attendance(self, obj):
        return Attendance.objects.filter(user=obj).count()
    total_attendance.short_description = "Total Attendance"


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'time', 'status', 'colored_status')
    list_filter = ('status', 'date', 'time')
    search_fields = ('user__userid', 'user__name')
    ordering = ('-date', '-time')
    list_per_page = 30
    date_hierarchy = 'date'
    autocomplete_fields = ('user',)
    actions = [mark_present, mark_absent]
    readonly_fields = ('date', 'time')

    # Colored status display
    def colored_status(self, obj):
        color = "green" if obj.status == "Present" else "red"
        return format_html('<b style="color:{};">{}</b>', color, obj.status)
    colored_status.short_description = "Status"
# Custom Admin Panel Branding
admin.site.site_header = "Facial Attendance Admin Panel"
admin.site.site_title = "Facial Attendance Admin"
admin.site.index_title = "Welcome to Attendance Management System"
