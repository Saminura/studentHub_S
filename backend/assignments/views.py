
import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone

from .models import Assignment, Submission
from students.models import Student


def assignment_list(request):
    if request.method != 'GET':
        return JsonResponse(
            {'success': False, 'error': 'Метод не поддерживается'},
            status=405
        )

    assignments = Assignment.objects.select_related(
        'group', 'subject', 'teacher'
    ).order_by('-created_at')

    group_id = request.GET.get('group')

    if group_id:
        assignments = assignments.filter(group_id=group_id)

    data = []

    for item in assignments:
        data.append({
            'id': item.id,
            'title': item.title,
            'description': item.description,
            'group': str(item.group),
            'group_id': item.group_id,
            'subject': str(item.subject),
            'subject_id': item.subject_id,
            'teacher': str(item.teacher),
            'deadline': item.deadline.isoformat(),
            'created_at': item.created_at.isoformat(),
        })

    return JsonResponse({
        'success': True,
        'count': len(data),
        'assignments': data
    })


@csrf_exempt
def submit_assignment(request):
    if request.method != 'POST':
        return JsonResponse(
            {'success': False, 'error': 'Используйте POST'},
            status=405
        )

    try:
        assignment_id = request.POST.get('assignment_id')
        student_id = request.POST.get('student_id')
        answer = request.POST.get('answer', '')
        uploaded_file = request.FILES.get('file')

        if not assignment_id or not student_id:
            return JsonResponse({
                'success': False,
                'error': 'Укажите задание и студента'
            }, status=400)

        assignment = Assignment.objects.get(id=assignment_id)
        student = Student.objects.get(id=student_id)

        submission = Submission(
            assignment=assignment,
            student=student,
            answer=answer,
            status=(
                'late'
                if timezone.now() > assignment.deadline
                else 'submitted'
            )
        )

        if uploaded_file:
            submission.file = uploaded_file

        submission.save()

        return JsonResponse({
            'success': True,
            'message': 'Работа успешно отправлена',
            'submission_id': submission.id,
            'status': submission.status
        }, status=201)

    except Assignment.DoesNotExist:
        return JsonResponse({
            'success': False,
            'error': 'Задание не найдено'
        }, status=404)

    except Student.DoesNotExist:
        return JsonResponse({
            'success': False,
            'error': 'Студент не найден'
        }, status=404)

    except Exception as error:
        return JsonResponse({
            'success': False,
            'error': str(error)
        }, status=400)
