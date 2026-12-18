from django.http import JsonResponse
from .models import Grade


def grades_list(request):
    if request.method != 'GET':
        return JsonResponse({
            'success': False,
            'message': 'Method not allowed'
        }, status=405)

    grades = Grade.objects.select_related(
        'student__user',
        'teacher__user',
        'subject',
        'assignment'
    ).all()

    data = []

    for grade in grades:
        student_name = (
            grade.student.user.get_full_name()
            or grade.student.user.username
        )

        teacher_name = ''

        if grade.teacher:
            teacher_name = (
                grade.teacher.user.get_full_name()
                or grade.teacher.user.username
            )

        data.append({
            'id': grade.id,
            'student': student_name,
            'student_id': grade.student.id,
            'teacher': teacher_name,
            'subject': grade.subject.name,
            'assignment': (
                grade.assignment.title
                if grade.assignment else None
            ),
            'score': grade.score,
            'max_score': grade.max_score,
            'comment': grade.comment,
            'created_at': grade.created_at.strftime('%d.%m.%Y')
        })

    return JsonResponse({
        'success': True,
        'count': len(data),
        'grades': data
    })
