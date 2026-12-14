from django.contrib import admin
from .models import Question,Choice

class ChoiceInline(admin.TabularInline):
  model = Choice
  extra = 2

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
  list_display = ["question_text","pub_date"]
  list_filter = ["pub_date"]
  search_fields = ["question_text"]
  inlines = [ChoiceInline]
