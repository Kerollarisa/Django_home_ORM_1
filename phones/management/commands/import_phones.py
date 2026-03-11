import csv
from django.core.management.base import BaseCommand
from phones.models import Phone
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Import phones from CSV file'

    def handle(self, *args, **options):
        # Очищаем существующие записи (опционально)
        Phone.objects.all().delete()
        
        # Открываем и читаем CSV файл
        with open('phones.csv', 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')
            
            for row in reader:
                # Создаем slug из имени
                slug = slugify(row['name'])
                
                # Проверяем уникальность slug
                base_slug = slug
                counter = 1
                while Phone.objects.filter(slug=slug).exists():
                    slug = f"{base_slug}-{counter}"
                    counter += 1
                
                # Создаем запись в БД
                phone = Phone.objects.create(
                    name=row['name'],
                    price=row['price'],
                    image=row['image'],
                    release_date=row['release_date'],
                    lte_exists=row['lte_exists'].lower() == 'true',
                    slug=slug
                )
                
                self.stdout.write(
                    self.style.SUCCESS(f'Successfully imported phone: {phone.name}')
                )
        
        self.stdout.write(
            self.style.SUCCESS('All phones imported successfully!')
        )