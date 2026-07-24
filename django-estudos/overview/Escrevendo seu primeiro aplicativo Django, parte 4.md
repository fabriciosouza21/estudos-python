
# escrevendo formulario

``` html
<form action="{% url 'polls:vote' question.id %}" method="post">
{% csrf_token %}
<fieldset>
    <legend><h1>{{ question.question_text }}</h1></legend>
    {% if error_message %}<p><strong>{{ error_message }}</strong></p>{% endif %}
    {% for choice in question.choice_set.all %}
        <input type="radio" name="choice" id="choice{{ forloop.counter }}" value="{{ choice.id }}">
        <label for="choice{{ forloop.counter }}">{{ choice.choice_text }}</label><br>
    {% endfor %}
</fieldset>
<input type="submit" value="Vote">
</form>
```

- Nós definimos os formilits `action` para , e nós conjunto . Usando (em oposição a ) é muito importante, porque o ato de submeter isso o formulário irá alterar o lado do servidor de dados. Sempre que você cria um formulário que se altera lado do servidor de dados, use . Esta dica é específica para Django; itroits boa prática de desenvolvimento web em geral.`{% url 'polls:vote' question.id %}``method="post"``method="post"``method="get"``method="post"`
-  `forloop.counter` indica quantas vezes o [`for`](https://docs.djangoproject.com/en/5.0/ref/templates/builtins/#std-templatetag-for) tag foi embora através do seu loop
- Em suma, todos os formulários POST que são direcionado para URLs internos deve usar o tag modelo.[`{% csrf_token %}`](https://docs.djangoproject.com/en/5.0/ref/templates/builtins/#std-templatetag-csrf_token)

``` python
from django.db.models import F
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from .models import Choice, Question


# ...
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # Redisplay the question voting form.
        return render(
            request,
            "polls/detail.html",
            {
                "question": question,
                "error_message": "You didn't select a choice.",
            },
        )
    else:
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
        # Always return an HttpResponseRedirect after successfully dealing
        # with POST data. This prevents data from being posted twice if a
        # user hits the Back button.
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))
```

- [`request.POST`](https://docs.djangoproject.com/en/5.0/ref/request-response/#django.http.HttpRequest.POST "django.http.HttpRequest.POST") é um dicionário objeto que permite acessar dados enviados pelo nome da chave. Neste caso, `request.POST['choice']` retorna o ID da escolha selecionada, como um corda. [`request.POST`](https://docs.djangoproject.com/en/5.0/ref/request-response/#django.http.HttpRequest.POST "django.http.HttpRequest.POST") os valores são sempre cordas.
    
    Note que o Django também fornece [`request.GET`](https://docs.djangoproject.com/en/5.0/ref/request-response/#django.http.HttpRequest.GET "django.http.HttpRequest.GET") para aceder aos dados GET da mesma forma – mas weilitre explicitamente usando [`request.POST`](https://docs.djangoproject.com/en/5.0/ref/request-response/#django.http.HttpRequest.POST "django.http.HttpRequest.POST") em nosso código, para garantir que os dados sejam apenas alterado através de uma chamada POST.
- request.POST['choice'] gerará KeyError se a escolha não tiver sido fornecida nos dados do POST. O código acima verifica se há KeyError e exibe novamente o formulário de pergunta com uma mensagem de erro se a opção não for fornecida.
- `F("votes") + 1` [instrui o banco de dados](https://docs.djangoproject.com/en/5.0/ref/models/expressions/#avoiding-race-conditions-using-f) aumentar a contagem de votos em 1.
- Depois de incrementar a contagem de opções, o código retorna um [`HttpResponseRedirect`](https://docs.djangoproject.com/en/5.0/ref/request-response/#django.http.HttpResponseRedirect "django.http.HttpResponseRedireto") em vez de um normal [`HttpResponse`](https://docs.djangoproject.com/en/5.0/ref/request-response/#django.http.HttpResponse "django.http.HttpResponse"). [`HttpResponseRedirect`](https://docs.djangoproject.com/en/5.0/ref/request-response/#django.http.HttpResponseRedirect "django.http.HttpResponseRedireto") um único argumento: o URL para o qual o usuário será redirecionado (veja o seguinte ponto para saber como construímos a URL neste caso).
	- Como o comentário do Python acima aponta, você deve sempre retornar um HttpResponseRedirect depois de lidar com sucesso com dados POST. Essa dica não é específica do Django; é uma boa prática de desenvolvimento web em geral.
- Neste exemplo, estamos usando a **função reverse()** no construtor HttpResponseRedirect. Essa função ajuda a evitar a necessidade de codificar um URL na função de visualização. Ela recebe o nome da exibição para a qual queremos passar o controle e a parte variável do padrão de URL que aponta para essa exibição. Nesse caso, usando o URLconf que configuramos no Tutorial 3, **essa chamada reverse() retornará uma string como**
```
"/polls/3/results/"
```


## Result

``` python
def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/results.html", {"question": question})
```

```
<h1>{{ question.question_text }}</h1>

<ul>
{% for choice in question.choice_set.all %}
    <li>{{ choice.choice_text }} -- {{ choice.votes }} vote{{ choice.votes|pluralize }}</li>
{% endfor %}
</ul>

<a href="{% url 'polls:detail' question.id %}">Vote again?</a>

```


## **Use visualizações genericas**: menos código é melhor

```
from django.urls import path

from . import views

app_name = "polls"
urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    path("<int:pk>/results/", views.ResultsView.as_view(), name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
]
```

Cada exibição genérica precisa saber em qual modelo estará atuando. Isso é fornecido usando o atributo model (neste exemplo, model = Question para DetailView e ResultsView) ou definindo o método get_queryset() (como mostrado em IndexView).

Observe que o nome do padrão correspondente nas cadeias de caminhos do segundo e os padrões mudaram de `<question_id>` para `<pk>`. Isto é necessário porque weilitll usar o [`DetailView`](https://docs.djangoproject.com/en/5.0/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView "django.views.generic.detail.DetailView") visão genérica para substituir o nosso `detail()` e `results()` visualizações e espera o valor da chave primária capturada da URL a ser chamada `"pk"`.

Por padrão, a “view” genérica [`DetailView`](https://docs.djangoproject.com/pt-br/5.0/ref/class-based-views/generic-display/#django.views.generic.detail.DetailView "django.views.generic.detail.DetailView") utiliza um template chamado ``<app name>/<model name>_detail.html`. Em nosso caso, ela vai utilizar o template `"polls/question_detail.html"``. O atributo `template_name` é usado para indicar ao Django para usar um nome de template em vez de auto gerar uma nome de template. Nós também especificamos `template_name` para a view de listagem de `results` – isto garante que a view de detalhe tem uma aparência quando renderizada, mesmo que sejam tanto um class:~django.views.generic.detail.DetailView por trás das cenas.

Semelhantemente, a view genérica [`ListView`](https://docs.djangoproject.com/pt-br/5.0/ref/class-based-views/generic-display/#django.views.generic.list.ListView "django.views.generic.list.ListView") utiliza um template chamado `<app name>/<model name>_list.html`; usamos `template_name` para informar [`ListView`](https://docs.djangoproject.com/pt-br/5.0/ref/class-based-views/generic-display/#django.views.generic.list.ListView "django.views.generic.list.ListView") para usar nossos templates `"polls/index.html"`.

Nas partes anteriores deste tutorial, os templates tem sido fornecidos com um contexto que contém as variáveis `question` e `latest_question_list`. Para a `DetailView` a variavel `question` é fornecida automaticamente – já que estamos usando um modelo Django (`Question`), Django é capaz de determinar um nome apropriado para a variável de contexto. Contudo, para ListView, a variável de contexto gerada automaticamente é `question_list`. Para sobrescrever nós fornecemos o atributo `context_object_name`, especificando que queremos usar `latest_question_list` no lugar. Como uma abordagem alternativa, você poderia mudar seus templates para casar o novo padrão das variáveis de contexto – mas é muito fácil dizer para o Django usar a variável que você quer.