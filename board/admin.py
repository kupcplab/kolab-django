from django.contrib import admin
from .models import Notice, Column

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'created_at')
    list_filter = ('author',)
    search_fields = ('title', 'content')
    ordering = ('-is_important', '-id',)

@admin.register(Column)
class ColumnAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at')
    search_fields = ('title',)
    ordering = ('-is_important', '-id',)



from django.contrib import admin
from .models import Qna, QnaComment


class QnaCommentInline(admin.TabularInline):
    model = QnaComment
    extra = 0
    readonly_fields = ('created_at',)


@admin.register(Qna)
class QnaAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'title',
        'author',
        'created_at',
        'is_public',
    )

    list_filter = (
        'created_at',
        'is_public',
    )

    search_fields = (
        'title',
        'author',
        'content',
    )

    list_editable = ('is_public',)

    inlines = [QnaCommentInline]


@admin.register(QnaComment)
class QnaCommentAdmin(admin.ModelAdmin):

    list_display = (
        'qna',
        'author',
        'content',
        'created_at',
    )

    search_fields = (
        'content',
        'qna__title',
    )

    list_filter = ('created_at',)
