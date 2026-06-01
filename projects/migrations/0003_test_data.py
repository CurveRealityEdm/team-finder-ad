from django.db import migrations


PROJECT_NAMES = [
    'MentorMatch — подбор учебных наставников',
    'RoomFlow — доска задач для квартирных проектов',
    'Campus Events — афиша университетских событий',
    'Budget Buddy — совместный контроль расходов',
    'Green Route — маршруты без лишних пересадок',
]


def create_test_projects(apps, schema_editor):
    CustomUser = apps.get_model('users', 'CustomUser')
    Project = apps.get_model('projects', 'Project')
    Skill = apps.get_model('projects', 'Skill')

    skill_names = ['Django', 'PostgreSQL', 'HTMX', 'JavaScript', 'Figma', 'Docker', 'REST API', 'Testing', 'Analytics', 'Product Design']
    skills_map = {name: Skill.objects.get_or_create(name=name)[0] for name in skill_names}
    users = {user.email: user for user in CustomUser.objects.all()}
    required = ['nina@crewspace.test', 'denis@crewspace.test', 'lera@crewspace.test', 'mentor@crewspace.test']
    if not all(email in users for email in required):
        return

    data = [
        {'owner': users['nina@crewspace.test'], 'name': PROJECT_NAMES[0], 'description': 'Сервис, где студент может найти наставника по теме, договориться о формате помощи и собрать мини-команду для подготовки.', 'skills': ['Django', 'Figma', 'Product Design'], 'participants': [users['denis@crewspace.test']]},
        {'owner': users['denis@crewspace.test'], 'name': PROJECT_NAMES[1], 'description': 'Лёгкая kanban-доска для бытовых и учебных команд: задачи, ответственные, комментарии и статусы.', 'skills': ['Django', 'PostgreSQL', 'JavaScript'], 'participants': [users['nina@crewspace.test']]},
        {'owner': users['lera@crewspace.test'], 'name': PROJECT_NAMES[2], 'description': 'Каталог событий в кампусе с фильтрами, карточками организаторов и возможностью собрать волонтёрскую команду.', 'skills': ['Analytics', 'REST API', 'Testing'], 'participants': [users['mentor@crewspace.test']]},
        {'owner': users['mentor@crewspace.test'], 'name': PROJECT_NAMES[3], 'description': 'Приложение для общих расходов в команде: категории, история платежей и понятная сводка по участникам.', 'skills': ['PostgreSQL', 'Docker', 'Testing'], 'participants': [users['lera@crewspace.test']]},
        {'owner': users['nina@crewspace.test'], 'name': PROJECT_NAMES[4], 'description': 'Прототип маршрутизатора по городу с акцентом на короткие пешие переходы и сохранение любимых маршрутов.', 'skills': ['HTMX', 'JavaScript', 'Product Design'], 'participants': [], 'status': 'closed'},
    ]
    for item in data:
        if Project.objects.filter(name=item['name']).exists():
            continue
        project = Project.objects.create(owner=item['owner'], name=item['name'], description=item['description'], status=item.get('status', 'open'))
        project.skills.add(*[skills_map[name] for name in item['skills']])
        project.participants.add(*item['participants'])


def delete_test_projects(apps, schema_editor):
    Project = apps.get_model('projects', 'Project')
    Project.objects.filter(name__in=PROJECT_NAMES).delete()


class Migration(migrations.Migration):
    dependencies = [('projects', '0002_initial'), ('users', '0002_test_data')]
    operations = [migrations.RunPython(create_test_projects, delete_test_projects)]
