from django import template
from django.db.models import F
from django.shortcuts import get_object_or_404, render
from django.http import Http404, HttpResponse, HttpResponseRedirect
from django.template import loader
from django.urls import reverse
from django.views import generic
from .models import Question, Choice
from django.utils import timezone

class IndexView(generic.ListView) :
    template_name = "polls/index.html"
    context_object_name = "latest_questions"

    def get_queryset(self):
        return Question.objects.filter(pub_date__lte = timezone.now()).order_by("-pub_date")[:5]

class DetailView(generic.DetailView) :
    model = Question
    template_name = "polls/details.html"

    def get_queryset(self):
        return Question.objects.filter(pub_date__lte= timezone.now())

class ResultView(generic.DetailView) :
    model = Question
    template_name = "polls/results.html"

def vote(request, question_id) :
    question = get_object_or_404(Question, pk=question_id)
    try :
        selected_choice = question.choice_set.get(pk = request.POST["choice"])
    except (KeyError, Choice.DoesNotExist) :
        return render(request, "polls/details.html", context={"question" : question, "error_message" : "No choice is selected."},)
    else :
        selected_choice.vote = F("votes") + 1
        selected_choice.save()
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))
    
