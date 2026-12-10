from django.db import models
from django_ckeditor_5.fields import CKEditor5Field

class ResearchProject(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    photo = models.ImageField(blank=True, upload_to='projects/research')
    url = models.URLField(blank=True)
    button_label = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class SocialProject(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    photo = models.ImageField(blank=True, upload_to='projects/social')
    url = models.URLField(blank=True)
    button_label = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class SelProgram(models.Model):
    """Social Projects 맨 위의 사회정서학습 영역. 비워 둔 항목은 화면에서 숨김."""
    is_visible = models.BooleanField('홈페이지에 보이기', default=True)
    title = models.CharField('제목', max_length=200)
    intro = models.TextField('소개 글', blank=True)
    emotions = models.CharField('감정 단어', max_length=200, blank=True, help_text='쉼표(,)로 구분해서 적어주세요.')
    gamification_title = models.CharField('게이미피케이션 소제목', max_length=200, blank=True)
    image1 = models.ImageField('이미지 1', blank=True, upload_to='projects/social')
    image2 = models.ImageField('이미지 2', blank=True, upload_to='projects/social')
    support_title = models.CharField('심리지원 프로그램 소제목', max_length=200, blank=True)
    support_text = models.TextField('심리지원 프로그램 설명', blank=True)
    student_title = models.CharField('학생 카드: 대상', max_length=200, blank=True)
    student_program = models.CharField('학생 카드: 프로그램', max_length=200, blank=True)
    student_time = models.CharField('학생 카드: 회기·시간', max_length=200, blank=True)
    teacher_title = models.CharField('교사 카드: 대상', max_length=200, blank=True)
    teacher_program = models.CharField('교사 카드: 프로그램', max_length=200, blank=True)
    teacher_time = models.CharField('교사 카드: 회기·시간', max_length=200, blank=True)
    parent_title = models.CharField('학부모 카드: 대상', max_length=200, blank=True)
    parent_program = models.CharField('학부모 카드: 프로그램', max_length=200, blank=True)
    parent_time = models.CharField('학부모 카드: 회기·시간', max_length=200, blank=True)
    director = models.CharField('프로그램 책임자', max_length=200, blank=True)
    effect_title = models.CharField('효과 검증 소제목', max_length=200, blank=True)
    effect_text = models.TextField('효과 검증 설명', blank=True)
    table_caption = models.CharField('표 설명', max_length=200, blank=True)
    table_rows = models.TextField('효과 검증 표', blank=True, help_text='한 줄에 한 변수씩, 칸은 | 로 구분: 변수 | 사전검사 | 사후검사 | 점수차이 | 표준오차 | t | 유의수준')
    extra = CKEditor5Field('추가 내용', blank=True, config_name='default')

    class Meta:
        verbose_name = '사회정서학습 (SEL)'
        verbose_name_plural = '사회정서학습 (SEL)'

    def __str__(self):
        return self.title

    def emotion_list(self):
        return [w.strip() for w in self.emotions.split(',') if w.strip()]

    def cards(self):
        cards = [
            (self.student_title, self.student_program, self.student_time),
            (self.teacher_title, self.teacher_program, self.teacher_time),
            (self.parent_title, self.parent_program, self.parent_time),
        ]
        return [c for c in cards if any(c)]

    def table(self):
        return [[c.strip() for c in line.split('|')] for line in self.table_rows.splitlines() if line.strip()]
