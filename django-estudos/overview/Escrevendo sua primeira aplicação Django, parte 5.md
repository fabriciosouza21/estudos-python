**Você pode ter criado um software brilhante, mas descobrirá que muitos outros desenvolvedores se recusarão a olhar para ele porque não há testes**; sem testes, eles não confiarão nele. Jacob Kaplan-Moss, um dos desenvolvedores originais do Django, diz: "**Código sem testes é quebrado por design**".

Assim, esses outros desenvolvedores procuram ver os testes do seu software antes de levar a sério, e isso é uma outra razão para você iniciar a escrita dos testes.

## Teste automatizado

``` python
import datetime

from django.test import TestCase
from django.utils import timezone

from .models import Question


class QuestionModelTests(TestCase):
    def test_was_published_recently_with_future_question(self):
        """
        was_published_recently() returns False for questions whose pub_date
        is in the future.
        """
        time = timezone.now() + datetime.timedelta(days=30)
        future_question = Question(pub_date=time)
        self.assertIs(future_question.was_published_recently(), False)
```


```
python manage.py test polls
```

- `manage.py test polls` looked for tests in the `polls` application
- ele encontrou uma subclass da classe [`django.test.TestCase`](https://docs.djangoproject.com/pt-br/5.0/topics/testing/tools/#django.test.TestCase "django.test.TestCase")
- ele cria um banco de dados especial com o propósito de teste
- ele procurou por métodos de test - aquele cujo nome começam com `test`
- em `test_was_published_recently_with_future_question` é criado uma instância de `Question` na qual o campo `pub_date` está 30 dias no futuro
- … e usando o método `assertIs()`, descobrimos que `was_published_recently()` retorna `True`, mas queremos que retorne `False`

``` python
import datetime

  

from django.test import TestCase

from django.utils import timezone

  

from .models import Question

  
  

class QuestionModelTests(TestCase):

def test_was_published_recently_with_future_question(self):

"""

was_published_recently() returns False for questions whose pub_date

is in the future.

"""

time = timezone.now() + datetime.timedelta(days=30)

future_question = Question(pub_date=time)

self.assertIs(future_question.was_published_recently(), False)

def test_was_published_recently_with_old_question(self):

"""

was_published_recently() returns False for questions whose pub_date

is older than 1 day.

"""

time = timezone.now() - datetime.timedelta(days=1, seconds=1)

old_question = Question(pub_date=time)

self.assertIs(old_question.was_published_recently(), False)

  
  

def test_was_published_recently_with_recent_question(self):

"""

was_published_recently() returns True for questions whose pub_date

is within the last day.

"""

time = timezone.now() - datetime.timedelta(hours=23, minutes=59, seconds=59)

recent_question = Question(pub_date=time)

self.assertIs(recent_question.was_published_recently(), True)

```

### Teste a View

```python
def create_question(question_text, days):
    """
    Create a question with the given `question_text` and published the
    given number of `days` offset to now (negative for questions published
    in the past, positive for questions that have yet to be published).
    """
    time = timezone.now() + datetime.timedelta(days=days)
    return Question.objects.create(question_text=question_text, pub_date=time)


class QuestionIndexViewTests(TestCase):
    def test_no_questions(self):
        """
        If no questions exist, an appropriate message is displayed.
        """
        response = self.client.get(reverse("polls:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No polls are available.")
        self.assertQuerySetEqual(response.context["latest_question_list"], [])

    def test_past_question(self):
        """
        Questions with a pub_date in the past are displayed on the
        index page.
        """
        question = create_question(question_text="Past question.", days=-30)
        response = self.client.get(reverse("polls:index"))
        self.assertQuerySetEqual(
            response.context["latest_question_list"],
            [question],
        )

    def test_future_question(self):
        """
        Questions with a pub_date in the future aren't displayed on
        the index page.
        """
        create_question(question_text="Future question.", days=30)
        response = self.client.get(reverse("polls:index"))
        self.assertContains(response, "No polls are available.")
        self.assertQuerySetEqual(response.context["latest_question_list"], [])

    def test_future_question_and_past_question(self):
        """
        Even if both past and future questions exist, only past questions
        are displayed.
        """
        question = create_question(question_text="Past question.", days=-30)
        create_question(question_text="Future question.", days=30)
        response = self.client.get(reverse("polls:index"))
        self.assertQuerySetEqual(
            response.context["latest_question_list"],
            [question],
        )

    def test_two_past_questions(self):
        """
        The questions index page may display multiple questions.
        """
        question1 = create_question(question_text="Past question 1.", days=-30)
        question2 = create_question(question_text="Past question 2.", days=-5)
        response = self.client.get(reverse("polls:index"))
        self.assertQuerySetEqual(
            response.context["latest_question_list"],
            [question2, question1],
        )
    ```




**Isso não importa**. Deixe-os crescer. Na maior parte, você pode escrever um teste uma vez e depois esqueça. Ele continuará desempenhando sua função útil à medida que você continua a desenvolver seu programa.

Enquanto seus testes são organizados de forma sensata, eles se tornarão incontroláveis. Boas regras incluem ter:

- um separado `TestClass` para cada modelo ou visualização
- um método de teste separado para cada conjunto de condições que você deseja testar
- nomes de métodos de teste que descrevem sua função