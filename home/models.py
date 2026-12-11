from django.db import models
from django_ckeditor_5.fields import CKEditor5Field

class About(models.Model):
    id = models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')
    photo = models.ImageField(blank=True, upload_to='home/about')
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Contact(models.Model):
    """Contact 페이지. 비워 둔 항목은 화면에서 숨김."""
    map_image = models.ImageField('지도 사진', blank=True, upload_to='home')
    map_caption = models.CharField('지도 아래 설명', max_length=200, blank=True)
    address_title = models.CharField('주소 제목', max_length=100, blank=True)
    address = models.TextField('주소', blank=True, help_text='줄을 바꾼 대로 보입니다.')
    info_title = models.CharField('연락처 제목', max_length=100, blank=True)
    info = models.TextField('연락처', blank=True, help_text='줄을 바꾼 대로 보입니다.')
    extra = CKEditor5Field('추가 내용', blank=True, config_name='default')

    class Meta:
        verbose_name = 'Contact'
        verbose_name_plural = 'Contact'

    def __str__(self):
        return 'Contact 페이지'
