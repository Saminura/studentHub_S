from django.http import JsonResponse
from .models import Material


def materials_list(request):
    if request.method != 'GET':
        return JsonResponse({
            'success': False,
            'message': 'Method not allowed'
        }, status=405)

    materials = Material.objects.select_related(
        'subject',
        'group',
        'teacher__user'
    ).all()

    data = []

    for material in materials:
        data.append({
            'id': material.id,
            'title': material.title,
            'description': material.description,
            'subject': material.subject.name,
            'group': material.group.name,
            'teacher': material.teacher.user.get_full_name()
                or material.teacher.user.username,
            'file': material.file.url if material.file else None,
            'uploaded_at': material.uploaded_at.strftime('%d.%m.%Y')
        })

    return JsonResponse({
        'success': True,
        'count': len(data),
        'materials': data
    })
