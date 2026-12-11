from django.shortcuts import render
from .models import ResearchProject, SocialProject, Module

def researchproject_list(request):
    qs = ResearchProject.objects.all()
    return render(request, 'projects/research/researchproject_list.html', {
        'researchproject_list' : qs,
    })

def socialproject_list(request):
    # 모듈과 일반 프로젝트를 admin의 "순서" 숫자대로 함께 보여줌
    modules = Module.objects.filter(is_visible=True).prefetch_related('blocks')
    items = sorted(
        [*modules, *SocialProject.objects.all()],
        key=lambda item: (item.order, not isinstance(item, Module), item.id),
    )
    return render(request, 'projects/social/socialproject_list.html', {
        'items' : items,
    })
