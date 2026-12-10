from django.contrib import admin
from .models import ResearchProject, SocialProject, SelProgram

@admin.register(ResearchProject)
class ResearchProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'photo', 'created_at', 'updated_at']
    list_display_links = ['title']
    search_fields = ['title']

@admin.register(SocialProject)
class SocialProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'photo', 'created_at', 'updated_at']
    list_display_links = ['title']
    search_fields = ['title']

@admin.register(SelProgram)
class SelProgramAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_visible']
    fieldsets = [
        (None, {'fields': ['is_visible', 'title', 'intro', 'emotions']}),
        ('행복 게이미피케이션', {'fields': ['gamification_title', 'image1', 'image2']}),
        ('심리지원 프로그램', {'fields': ['support_title', 'support_text',
            'student_title', 'student_program', 'student_time',
            'teacher_title', 'teacher_program', 'teacher_time',
            'parent_title', 'parent_program', 'parent_time', 'director']}),
        ('프로그램 효과 검증', {'fields': ['effect_title', 'effect_text', 'table_caption', 'table_rows']}),
        ('추가 내용', {'fields': ['extra']}),
    ]

    def has_add_permission(self, request):
        # 화면에는 하나만 쓰므로, 이미 있으면 새로 만들지 않음
        return not SelProgram.objects.exists()
