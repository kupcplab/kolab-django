from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.db import migrations

# 지금까지 화면에 적혀 있던 내용을 그대로 옮겨 담음
DATA = {
    'title': '사회정서학습 (SEL: Social and Emotional Learning)',
    'intro': '사회정서학습은 아동 및 청소년이 자신의 감정을 이해하고 조절하며, 타인의 감정과 관점을 공감하고, 좋은 대인관계를 형성하며, 책임 있는 의사결정을 할 수 있도록 돕기 위해 사회정서 역량을 배우고 훈련하는 교육 과정입니다. 여기서 말하는 사회정서는 개인적인 정서와는 다른 것입니다. 개인적인 정서 혹은 기본정서(행복, 슬픔, 공포, 분노, 혐오, 놀람)는 타고나는 것으로 특별한 학습 과정을 필요로 하지 않습니다. 하지만 기쁨, 희망, 사랑, 연민, 믿음, 용서, 감사, 경외감이라는 사회정서는 인생이라는 학교에서 반드시 한 번은 제대로 배워야지만 활용할 수 있습니다. 긍정심리 기반 사회정서학습 프로그램은 초등학교, 중학교, 고등학교 학생들이 개인 활동과 모둠활동을 병행하는 과정을 통해 이러한 사회정서를 배우고 훈련함으로써 AI와 로봇 시대에 성숙하고 행복한 인재로 성장할 수 있도록 돕습니다.',
    'emotions': '기쁨, 희망, 사랑, 연민, 믿음, 용서, 감사, 경외감',
    'gamification_title': '행복 게이미피케이션 (Happiness Gamification)',
    'support_title': '행복한 학교를 위한 심리지원 프로그램',
    'support_text': '학생·교사·학부모 3POINT 개입을 통한 통합적 학교행복증진 프로젝트입니다. 초등학교, 중학교, 고등학교의 학생·교사·학부모를 대상으로 하며, 긍정심리 기반의 심리서비스를 활용한 행복한 학교 문화 조성을 목표로 합니다.',
    'director': '프로그램 책임자: 고려대학교 심리학부 고영건 교수',
    'effect_title': '프로그램 효과 검증',
    'effect_text': '동부 어울림학교 프로그램(동부교육지원청–고려대학교 심리학부 MOU)에서 초등학교와 중학교 각 2개 학교를 대상으로 5회기 시범사업을 진행했습니다. 프로그램 전후를 비교했을 때 모든 측정 변인에서 통계적으로 유의미한 효과가 나타났습니다.',
    'table_caption': '참여인원 534명, 짝지어진 t검정',
    'table_rows': '정신적 웰빙 | 45.64 | 47.49 | 1.85 | 0.37 | 5.03 | < .001\n심리적 부적응 | 19.03 | 17.36 | -1.67 | 0.19 | -8.94 | < .001\n우울 | 4.44 | 3.79 | -0.65 | 0.14 | -4.74 | < .001\n학교폭력예방활동 효과성 | 10.24 | 10.37 | 0.12 | 0.04 | 2.81 | .005\n최상위 긍정감정 | 3.20 | 3.29 | 0.08 | 0.03 | 3.14 | .002',
    'student_title': '학생',
    'student_program': '긍정심리 기반 사회정서학습 프로그램',
    'student_time': '현장 수요에 따라 5~15회기',
    'teacher_title': '교사',
    'teacher_program': '행복한 교사를 위한 심리교육',
    'teacher_time': '현장 수요에 따라 특강 또는 4회기',
    'parent_title': '학부모',
    'parent_program': '행복한 학부모를 위한 심리교육',
    'parent_time': '특강 (1시간 30분~2시간)',
}


def fill(apps, schema_editor):
    SelProgram = apps.get_model('projects', 'SelProgram')
    if SelProgram.objects.exists():
        return
    obj = SelProgram(**DATA)
    for field, name in [('image1', 'elementary.jpg'), ('image2', 'teen.jpg')]:
        path = Path(settings.BASE_DIR) / 'static' / 'images' / 'sel' / name
        with path.open('rb') as f:
            getattr(obj, field).save('sel_' + name, File(f), save=False)
    obj.save()


class Migration(migrations.Migration):
    dependencies = [('projects', '0005_selprogram')]
    operations = [migrations.RunPython(fill, migrations.RunPython.noop)]
