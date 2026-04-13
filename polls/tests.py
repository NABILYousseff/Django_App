import datetime
from django.http import response
from django.urls import reverse
from django.test import TestCase
from django.utils import timezone

from .models import Question
# Create your tests here.


class QuestionModelTest(TestCase) :
    def test_was_published_recently_with_old_question(self) :
       time = timezone.now() - datetime.timedelta(days=1, seconds= 1)
       old_question  = Question(pub_date=time)
       self.assertIs(old_question.was_published_recently(), False)

    def test_was_published_recently_with_recent_question(self) :
       time = timezone.now() - datetime.timedelta(hours=23, minutes=59, seconds= 59)
       recent_question = Question(pub_date=time)
       self.assertIs(recent_question.was_published_recently(), True)

      

def create_question(question_text, days) : 
   time = timezone.now() + datetime.timedelta(days= days)
   return Question.objects.create(question_txt = question_text, pub_date= time)


class QuestionIndexViewTests(TestCase) :
   def test_no_questions(self) :
      response = self.client.get(reverse("polls:index"))
      self.assertEqual(response.status_code, 200)
      self.assertContains(response, "No polls are available")
      self.assertQuerySetEqual(response.context["latest_questions"], [])

   def test_past_questions(self) :
      question = create_question("How many past qsts we have ?", days=-30)
      response = self.client.get(reverse("polls:index"))
      self.assertQuerySetEqual(response.context["latest_questions"], [question])

   def test_future_question(self) :
      create_question("How many future qsts we have ?", days=30)
      response = self.client.get(reverse("polls:index"))
      self.assertContains(response, "No polls are available")
      self.assertQuerySetEqual(response.context["latest_questions"], [])
   
   def test_past_and_future_question(self) : 
      question = create_question("How many past qsts we have ?", days=-30)
      create_question("How many future qsts we have ?", days=30)
      response = self.client.get(reverse("polls:index"))
      self.assertQuerySetEqual(response.context["latest_questions"], [question])
   
   def test_two_past_question(self) :
      question_1 = create_question("first : How many past qsts we have ?", days=-30)
      question_2 = create_question("second : How many past qsts we have ?", days=-5)
      response = self.client.get(reverse("polls:index"))
      self.assertQuerySetEqual(response.context["latest_questions"], [question_2, question_1])

      
class QuestionDetailViewTests(TestCase) :
   def test_future_question(self) :
      future_question = create_question(question_text= "Future Question.", days=5)
      url = reverse("polls:details", args  = (future_question.id,))
      response = self.client.get(url)
      self.assertEqual(response.status_code, 404)

   def test_past_question(self) :
      past_question = create_question("Hey past qst !", days=-5)
      url = reverse("polls:details", args=(past_question.id,))
      response = self.client.get(url)
      self.assertEqual(response.status_code, 200)
      self.assertContains(response, past_question.question_txt)
      
