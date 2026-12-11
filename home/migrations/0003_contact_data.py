from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.db import migrations


def fill(apps, schema_editor):
    Contact = apps.get_model('home', 'Contact')
    if Contact.objects.exists():
        return
    contact = Contact(
        address_title='Address',
        address=(
            '(02841) 서울시 성북구 안암로 145 인문계 캠퍼스 법학관 구관 303호\n\n'
            'Room 303, Korea University Law Building (Old),\n'
            '145 Anam-ro, Seongbuk-gu, Seoul 02841, Republic of Korea'
        ),
        info_title='Contact Information',
        info='E-mail: elip@korea.ac.kr',
    )
    path = Path(settings.BASE_DIR) / 'static' / 'images' / 'contact_map_2.png'
    with path.open('rb') as f:
        contact.map_image.save('contact_map.png', File(f), save=False)
    contact.save()


class Migration(migrations.Migration):
    dependencies = [('home', '0002_contact')]
    operations = [migrations.RunPython(fill, migrations.RunPython.noop)]
