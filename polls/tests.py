import datetime

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Question


def create_question(text, days):
    """Crée une question publiée il y a `days` jours (négatif = passé, positif = futur)."""
    return Question.objects.create(
        question_text=text,
        pub_date=timezone.now() + datetime.timedelta(days=days),
    )


class QuestionModelTests(TestCase):
    def test_question_future_pas_recente(self):
        question = create_question("Futur", days=30)
        self.assertFalse(question.was_published_recently())

    def test_question_ancienne_pas_recente(self):
        question = create_question("Ancienne", days=-2)
        self.assertFalse(question.was_published_recently())

    def test_question_recente(self):
        question = Question(pub_date=timezone.now() - datetime.timedelta(hours=1))
        self.assertTrue(question.was_published_recently())


class QuestionViewTests(TestCase):
    def test_index_affiche_les_questions(self):
        create_question("Quoi de neuf ?", days=-1)
        response = self.client.get(reverse("polls:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Quoi de neuf ?")

    def test_detail_question_inexistante_404(self):
        response = self.client.get(reverse("polls:detail", args=(999,)))
        self.assertEqual(response.status_code, 404)

    def test_texte_echappe_contre_xss(self):
        question = create_question("<script>alert('x')</script>", days=-1)
        response = self.client.get(reverse("polls:detail", args=(question.id,)))
        self.assertNotContains(response, "<script>")
        self.assertContains(response, "&lt;script&gt;")
