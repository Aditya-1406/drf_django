from django.contrib import admin
from .models import Student

# Register your models here.
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'student_id',)
    search_fields = ('name',)
    sortable_by = ('student_id',)

admin.site.register(Student,StudentAdmin)