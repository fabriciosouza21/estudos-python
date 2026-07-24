
this tutorial provides basic instruction in the use of URLconfs

1- escrever as viwes

``` python
def detail(request, question_id):
    return HttpResponse("You're looking at question %s." % question_id)


def results(request, question_id):
    response = "You're looking at the results of question %s."
    return HttpResponse(response % question_id)


def vote(request, question_id):
    return HttpResponse("You're voting on question %s." % question_id)
```

2 - polls urls

``` js
from django.urls import path

from . import views

urlpatterns = [
    # ex: /polls/
    path("", views.index, name="index"),
    # ex: /polls/5/ - rota dinamica
    path("<int:question_id>/", views.detail, name="detail"),
    # ex: /polls/5/results/ 
    path("<int:question_id>/results/", views.results, name="results"),
    # ex: /polls/5/vote/
    path("<int:question_id>/vote/", views.vote, name="vote"),
]
```

Quando alguém solicita uma página do seu site – digamos, “/polls/34/”, Django carregará o `mysite.urls` Módulo Python porque itirates apontado pelo [`ROOT_URLCONF`](https://docs.djangoproject.com/en/5.0/ref/settings/#std-setting-ROOT_URLCONF) configuração

### rotas dinamicas
``` python
 path("<int:question_id>/results/", views.results, name="results"),
 ```

 Encontra a variável nomeada `urlpatterns` e atravessa os padrões em ordem. Depois de encontrar a partida em `'polls/'`, ele retira o texto correspondente (`"polls/"`) e envia o texto restante – `"34/"` – para o URLconf ‘polls.urls’ para processamento posterior. Ali está jogos `'<int:question_id>/'`

### Escreva pontos de vista que realmente que realmente façam algo

**tem um padrão de caminho de pasta para templates** 

 Em outras palavras, seu modelo deve estar em `polls/templates/polls/index.html`. Por causa de como o `app_directories` template loader funciona como descrito acima, você pode se referir a este modelo dentro Django como `polls/index.html`.

``` python
{% if latest_question_list %}
    <ul>
    {% for question in latest_question_list %}
        <li><a href="/polls/{{ question.id }}/">{{ question.question_text }}</a></li>
    {% endfor %}
    </ul>
{% else %}
    <p>No polls are available.</p>
{% endif %}
```

``` python
from django.shortcuts import render

from .models import Question

def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    context = {"latest_question_list": latest_question_list}
    return render(request, "polls/index.html", context)
```

### http 404

``` python
from django.shortcuts import get_object_or_404, render

from .models import Question


# ...
def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/detail.html", {"question": question})
```

O [`get_object_or_404()`](https://docs.djangoproject.com/en/5.0/topics/http/shortcuts/#django.shortcuts.get_object_or_404 "django.cortcuts.get_object_or_404") função leva um modelo Django como seu primeiro argumento e um número arbitrário de argumentos de palavras-chave, que passa para o [`get()`](https://docs.djangoproject.com/en/5.0/ref/models/querysets/#django.db.models.query.QuerySet.get "django.db.models.query.QuerySet.get") função do gerente do modelo. Isso aumenta [`Http404`](https://docs.djangoproject.com/en/5.0/topics/http/views/#django.http.Http404 "django.http.Http404") se o objeto não existe.

> [!NOTE]
> Filosofia
> 
> Por que usamos uma função auxiliar [`get_object_or_404()`](https://docs.djangoproject.com/en/5.0/topics/http/shortcuts/#django.shortcuts.get_object_or_404 "django.cortcuts.get_object_or_404") em vez de pegar automaticamente o [`ObjectDoesNotExist`](https://docs.djangoproject.com/en/5.0/ref/exceptions/#django.core.exceptions.ObjectDoesNotExist "django.core.exceptions.ObjectDoesNotExist") exceções em um nível superior ou com a API do modelo aumentada [`Http404`](https://docs.djangoproject.com/en/5.0/topics/http/views/#django.http.Http404 "django.http.Http404") em vez de [`ObjectDoesNotExist`](https://docs.djangoproject.com/en/5.0/ref/exceptions/#django.core.exceptions.ObjectDoesNotExist "django.core.exceptions.ObjectDoesNotExist")?
> 
> Porque isso acoplaria a camada do modelo à camada de visualização. Um dos os principais objetivos de design do Django é manter o acoplamento frouxo. Alguns o acoplamento controlado é introduzido no [`django.shortcuts`](https://docs.djangoproject.com/en/5.0/topics/http/shortcuts/#module-django.shortcuts "shortcuts: Atalhos de conveniência que abrangem vários níveis da pilha MVC do Django.") módulo.


Há também um [`get_list_or_404()`](https://docs.djangoproject.com/en/5.0/topics/http/shortcuts/#django.shortcuts.get_list_or_404 "django.shortcuts.get_list_ou_404") função, que funciona assim como [`get_object_or_404()`](https://docs.djangoproject.com/en/5.0/topics/http/shortcuts/#django.shortcuts.get_object_or_404 "django.cortcuts.get_object_or_404") – exceto usando [`filter()`](https://docs.djangoproject.com/en/5.0/ref/models/querysets/#django.db.models.query.QuerySet.filter "django.db.models.query.QuerySet.filtro") em vez de [`get()`](https://docs.djangoproject.com/en/5.0/ref/models/querysets/#django.db.models.query.QuerySet.get "django.db.models.query.QuerySet.get"). Isso aumenta [`Http404`](https://docs.djangoproject.com/en/5.0/topics/http/views/#django.http.Http404 "django.http.Http404") se a lista estiver vazia.


### use o sistema de modelos

``` html
<h1>{{ question.question_text }}</h1>
<ul>
{% for choice in question.choice_set.all %}
    <li>{{ choice.choice_text }}</li>
{% endfor %}
</ul>
```


### Removendo urls codificados em modelos

utilizando os nomes ao invez de caminhos, algo similar ao angular

```
path("<int:question_id>/", views.detail, name="detail"),
```

``` 
<li><a href="{% url 'detail' question.id %}">{{ question.question_text }}</a></li>
```

Se você quiser alterar a URL da visualização de detalhes das pesquisas para outra coisa, talvez para algo como `polls/specifics/12/` em vez de fazê-lo no modelo (ou modelos) em que você o alteraria `polls/urls.py`:


## Namespacing nomes url

adicionar namespaces ao seu URLconf. No `polls/urls.py` arquivo, vá em frente e adicione um `app_name` para definir o namespace do aplicativo:

``` python
from django.urls import path

from . import views

app_name = "polls"
urlpatterns = [
    path("", views.index, name="index"),
    path("<int:question_id>/", views.detail, name="detail"),
    path("<int:question_id>/results/", views.results, name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
]
```

``` html
<li><a href="{% url 'polls:detail' question.id %}">{{ question.question_text }}</a></li>
```