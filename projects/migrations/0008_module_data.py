from django.db import migrations


def move(apps, schema_editor):
    SelProgram = apps.get_model('projects', 'SelProgram')
    SocialProject = apps.get_model('projects', 'SocialProject')
    Module = apps.get_model('projects', 'Module')
    Block = apps.get_model('projects', 'Block')

    # 지금 화면의 순서를 그대로 숫자로 옮김 (사회정서학습 10, 그 아래 20, 30, ...)
    first = ['사랑의 심리학', 'Self-X Project']
    projects = sorted(
        SocialProject.objects.order_by('id'),
        key=lambda p: first.index(p.title.strip()) if p.title.strip() in first else len(first),
    )
    for number, project in enumerate(projects, start=2):
        SocialProject.objects.filter(pk=project.pk).update(order=number * 10)

    # admin에서 고친 최신 내용을 블록으로 옮김. 원래 데이터는 지우지 않음
    for sel in SelProgram.objects.order_by('id'):
        module = Module.objects.create(title=sel.title, order=10, is_visible=sel.is_visible)
        cards = [
            (sel.student_title, sel.student_program, sel.student_time),
            (sel.teacher_title, sel.teacher_program, sel.teacher_time),
            (sel.parent_title, sel.parent_program, sel.parent_time),
        ]
        header = '변수 | 사전검사 | 사후검사 | 점수차이 | 표준오차 | t | 유의수준'
        blocks = [
            dict(kind='text', text=sel.intro),
            dict(kind='chips', text=sel.emotions),
            dict(kind='images', subtitle=sel.gamification_title, image1=sel.image1.name, image2=sel.image2.name),
            dict(kind='text', subtitle=sel.support_title, text=sel.support_text),
            dict(kind='cards', text='\n'.join(' | '.join(c) for c in cards if any(c)), note=sel.director),
            dict(kind='text', subtitle=sel.effect_title, text=sel.effect_text),
            dict(kind='table', text=header + '\n' + sel.table_rows if sel.table_rows else '', note=sel.table_caption),
            dict(kind='free', rich=sel.extra),
        ]
        number = 0
        for data in blocks:
            if any(value for key, value in data.items() if key != 'kind'):
                number += 10
                Block.objects.create(module=module, order=number, **data)


class Migration(migrations.Migration):
    dependencies = [('projects', '0007_module_block')]
    operations = [migrations.RunPython(move, migrations.RunPython.noop)]
