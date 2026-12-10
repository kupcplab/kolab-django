from django.shortcuts import render
from .models import ResearchProject, SocialProject, SelProgram

def researchproject_list(request):
    qs = ResearchProject.objects.all()
    return render(request, 'projects/research/researchproject_list.html', {
        'researchproject_list' : qs,
    })

def socialproject_list(request):
    # 여기에 적은 제목 순서대로 위에 보이고, 나머지는 등록한 순서대로 아래에 보임
    # (사회정서학습은 admin의 "사회정서학습 (SEL)"에서 수정하며, 항상 맨 위에 표시)
    first = ['사랑의 심리학', 'Self-X Project']
    qs = sorted(
        SocialProject.objects.order_by('id'),
        key=lambda p: first.index(p.title.strip()) if p.title.strip() in first else len(first),
    )
    return render(request, 'projects/social/socialproject_list.html', {
        'socialproject_list' : qs,
        'sel' : SelProgram.objects.filter(is_visible=True).first(),
    })
