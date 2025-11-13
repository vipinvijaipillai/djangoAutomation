from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Greeting user"

    def add_arguments(self, parser):
        parser.add_argument('name', type=str, help='Specifies username')

    def handle(self, *args, **kwargs):
        name = kwargs['name']
        greeting = f'Hi {name}, Mrng!'
        self.stderr.write(greeting)
