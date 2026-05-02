# core/management/commands/load_chatbot_faqs.py
import json
from django.core.management.base import BaseCommand
from core.models import ChatbotFAQ

class Command(BaseCommand):
    help = 'Load chatbot FAQs from JSON file'

    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str)

    def handle(self, *args, **kwargs):
        file_path = kwargs['file_path']

        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            for item in data:
                ChatbotFAQ.objects.get_or_create(
                    question=item['question'],
                    answer=item['answer']
                )
        self.stdout.write(self.style.SUCCESS('Successfully loaded FAQs'))