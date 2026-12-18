
from django.http import JsonResponse
from .models import Schedule


def schedule_list(request):
    if request.method != 'GET':
        return JsonResponse(
            {'error': 'Метод не поддерживается'},
            status=405
        )

    schedules = Schedule.objects.select_related(
        'group',
        'subject',
        'teacher'
    ).all()

    group_id = request.GET.get('group')
    day = request.GET.get('day')

    if group_id:
        schedules = schedules.filter(group_id=group_id)

    if day:
        schedules = schedules.filter(day=day)

    data = []

    for item in schedules:
        data.append({
            'id': item.id,
            'group': str(item.group),
            'subject': str(item.subject),
            'teacher': str(item.teacher) if item.teacher else '',
            'day': item.day,
            'day_display': item.get_day_display(),
            'start_time': item.start_time.strftime('%H:%M'),
            'end_time': item.end_time.strftime('%H:%M'),
            'classroom': item.classroom,
        })

    return JsonResponse({
        'success': True,
        'count': len(data),
        'schedules': data
    })
