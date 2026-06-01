from django.db import migrations


TEST_PASSWORD_HASHES = {
    'nina@crewspace.test': 'pbkdf2_sha256$1000000$nina$SHs6ZjUXpO43f1nfYWj26WzjMCFbsilIgdzj4R0iyU8=',
    'denis@crewspace.test': 'pbkdf2_sha256$1000000$denis$HdnNTilR/m4ClrRtYIFRKVaT4q2l9WVu7Cp54TPkcyw=',
    'lera@crewspace.test': 'pbkdf2_sha256$1000000$lera$Kk/acLRJODjkLVl6Pc4sk4wuxekzqX5kZ402Y5zpnA8=',
    'mentor@crewspace.test': 'pbkdf2_sha256$1000000$mentor$xPWvY01wLn5pJVh3+AaYWWUrvlRyrTv+23BfVFdlNpM=',
    'admin@crewspace.test': 'pbkdf2_sha256$1000000$admin2$HqMSiymhz9E/CFSPz3PkOa6KbKdZ4a29hZHbaqzFJjs=',
}


def create_test_users(apps, schema_editor):
    CustomUser = apps.get_model('users', 'CustomUser')
    users_data = [
        {'email': 'nina@crewspace.test', 'name': 'Нина', 'surname': 'Орлова', 'about': 'Занимаюсь интерфейсами и люблю превращать сырые идеи в понятные прототипы.', 'phone': '+7 901 120 45 10', 'github_url': 'https://github.com/nina-orlova'},
        {'email': 'denis@crewspace.test', 'name': 'Денис', 'surname': 'Крылов', 'about': 'Пишу backend на Python, работаю с PostgreSQL и API для командных сервисов.', 'phone': '+7 901 120 45 11', 'github_url': 'https://github.com/denis-krylov'},
        {'email': 'lera@crewspace.test', 'name': 'Валерия', 'surname': 'Морозова', 'about': 'Интересуюсь аналитикой продукта, проверкой гипотез и пользовательскими сценариями.', 'phone': '+7 901 120 45 12', 'github_url': 'https://github.com/lera-morozova'},
        {'email': 'mentor@crewspace.test', 'name': 'Артём', 'surname': 'Соколов', 'about': 'Fullstack-разработчик: беру задачи от модели данных до страницы в браузере.', 'phone': '+7 901 120 45 13', 'github_url': 'https://github.com/artem-sokolov'},
        {'email': 'admin@crewspace.test', 'name': 'Review', 'surname': 'Admin', 'about': 'Администратор демонстрационного стенда.', 'phone': '', 'github_url': '', 'is_staff': True, 'is_superuser': True},
    ]
    for data in users_data:
        email = data['email']
        if CustomUser.objects.filter(email=email).exists():
            continue
        user = CustomUser(**data)
        user.password = TEST_PASSWORD_HASHES[email]
        user.is_active = True
        user.save()


def delete_test_users(apps, schema_editor):
    CustomUser = apps.get_model('users', 'CustomUser')
    CustomUser.objects.filter(email__in=list(TEST_PASSWORD_HASHES)).delete()


class Migration(migrations.Migration):
    dependencies = [('users', '0001_initial')]
    operations = [migrations.RunPython(create_test_users, delete_test_users)]
