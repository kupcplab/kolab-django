from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.http import HttpResponseForbidden
from django.db.models import Q, Count
from .models import Notice, Column, Qna
from .forms import QnaForm, QnaCommentForm

def notice_list(request):
    query = request.GET.get('q', '')
    
    notice_list = Notice.objects.all()

    if query:
        notice_list = notice_list.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )

    paginator = Paginator(notice_list, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    start_num = page_obj.paginator.count - (page_obj.number - 1) * paginator.per_page
    numbered_notices = []
    for i, notice in enumerate(page_obj):
        numbered_notices.append({
            'notice': notice,
            'num': start_num - i
        })

    context = {
        'page_obj': page_obj,
        'numbered_notices': numbered_notices,
        'query': query,
    }

    return render(request, 'board/notice/notice_list.html', context)


def notice_detail(request, pk):
    notice = get_object_or_404(Notice, pk=pk)
    return render(request, 'board/notice/notice_detail.html', {
        'notice': notice
    })

def column_list(request):
    query = request.GET.get('q', '')
    
    column_list = Column.objects.all()

    if query:
        column_list = column_list.filter(
            Q(title__icontains=query)
        )

    paginator = Paginator(column_list, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    start_num = page_obj.paginator.count - (page_obj.number - 1) * paginator.per_page
    numbered_columns = []
    for i, column in enumerate(page_obj):
        numbered_columns.append({
            'column': column,
            'num': start_num - i
        })

    context = {
        'page_obj': page_obj,
        'numbered_columns': numbered_columns,
        'query': query,
    }

    return render(request, 'board/column/column_list.html', context)



def qna_list(request):
    query = request.GET.get('q', '').strip()[:200]

    qnas = Qna.objects.filter(is_public=True)

    if query:
        qnas = qnas.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(author__icontains=query)
        )

    qnas = qnas.annotate(
        comment_count=Count('comments')
    ).order_by('-id')

    paginator = Paginator(qnas, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    start_num = (
        paginator.count
        - (page_obj.number - 1) * paginator.per_page
    )

    numbered_qnas = []

    for i, qna in enumerate(page_obj):
        numbered_qnas.append({
            'qna': qna,
            'num': start_num - i
        })

    context = {
        'page_obj': page_obj,
        'numbered_qnas': numbered_qnas,
        'query': query,
    }

    return render(
        request,
        'board/qna/qna_list.html',
        context
    )


def qna_detail(request, pk):
    qna = get_object_or_404(
        Qna,
        pk=pk,
        is_public=True
    )

    can_comment = (
        request.user.is_authenticated
        and request.user.is_staff
        and request.user.has_perm('board.add_qnacomment')
    )

    if request.method == 'POST':

        if not can_comment:
            return HttpResponseForbidden(
                '댓글 작성 권한이 없습니다.'
            )

        form = QnaCommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.qna = qna
            comment.author = request.user
            comment.save()

            return redirect(
                'board:qna_detail',
                pk=qna.pk
            )

    else:
        form = QnaCommentForm()

    context = {
        'qna': qna,
        'comments': qna.comments.all(),
        'form': form,
        'can_comment': can_comment,
    }

    return render(
        request,
        'board/qna/qna_detail.html',
        context
    )


def qna_create(request):

    if request.method == 'POST':
        form = QnaForm(request.POST)

        if form.is_valid():
            qna = form.save()

            return redirect(
                'board:qna_detail',
                pk=qna.pk
            )

    else:
        form = QnaForm()

    return render(
        request,
        'board/qna/qna_form.html',
        {'form': form}
    )
