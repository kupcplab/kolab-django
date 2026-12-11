from django import forms
from django.contrib import admin
from .models import ResearchProject, SocialProject, Module, Block

@admin.register(ResearchProject)
class ResearchProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'photo', 'created_at', 'updated_at']
    list_display_links = ['title']
    search_fields = ['title']

@admin.register(SocialProject)
class SocialProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'description', 'photo', 'created_at', 'updated_at']
    list_display_links = ['title']
    list_editable = ['order']
    ordering = ['order', 'id']
    search_fields = ['title']


class BlockForm(forms.ModelForm):
    # "복사" 버튼으로 만든 블록이면 원본 번호가 담김 (이미지를 이어받기 위함)
    copy_from = forms.IntegerField(required=False, widget=forms.HiddenInput)

    def save(self, commit=True):
        source_id = self.cleaned_data.get('copy_from')
        if source_id and not self.instance.pk:
            source = Block.objects.filter(pk=source_id).first()
            for name in ['image1', 'image2']:
                # 새 파일을 고르지 않았으면 원본 이미지를 그대로 사용
                if source and not self.cleaned_data.get(name):
                    setattr(self.instance, name, getattr(source, name).name)
        return super().save(commit)


class BlockInline(admin.StackedInline):
    model = Block
    form = BlockForm
    extra = 0
    fields = ['kind', 'order', 'subtitle', 'text', 'image1', 'image2', 'rich', 'note', 'copy_from']


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_visible']
    list_editable = ['order', 'is_visible']
    inlines = [BlockInline]
    actions = ['copy_modules']

    class Media:
        js = ['module_admin.js']

    @admin.action(description='선택한 모듈 복사하기 (사본은 숨김 상태)')
    def copy_modules(self, request, queryset):
        for module in queryset:
            blocks = list(module.blocks.all())
            module.pk = None
            module.title = f'{module.title} (복사본)'[:200]
            module.is_visible = False
            module.save()
            for block in blocks:
                block.pk = None
                block.module = module
                block.save()
        self.message_user(request, f'{len(queryset)}개 모듈을 복사했습니다. 수정한 뒤 "홈페이지에 보이기"를 켜 주세요.')
