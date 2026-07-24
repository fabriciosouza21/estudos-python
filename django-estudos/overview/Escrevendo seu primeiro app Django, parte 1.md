
## criando o projeto

``` bash
django-admin startproject mysite

```

- O diretório raiz `mysite/` é um contêiner para o seu projeto. Seu nome não importa para o Django; você pode renomeá-lo para qualquer nome que você quiser.
- `manage.py`: um utilitário de linha de comando que permite a você interagir com esse projeto Django de várias maneiras. Você pode ler todos os detalhes sobre o `manage.py` em [django-admin and manage.py](https://docs.djangoproject.com/pt-br/5.0/ref/django-admin/).
- O diretório `mysite/` interior é o pacote Python para o seu projeto. Seu nome é o nome do pacote Python que você vai precisar usar para importar coisas do seu interior (por exemplo, `mysite.urls`).
- `mysite/__init__.py`: um arquivo vazio que diz ao Python que este diretório deve ser considerado um pacote Python. Se você é um iniciante Python, leia [mais sobre pacotes](https://docs.python.org/3/tutorial/modules.html#tut-packages "(em Python v3.12)") na documentação oficial do Python.
- `mysite/settings.py`: configurações para este projeto Django. [Configurações do Django](https://docs.djangoproject.com/pt-br/5.0/topics/settings/) irá revelar para você tudo sobre o funcionamento do `settings`.
- `mysite/urls.py`: as declarações de URLs para este projeto Django; um “índice” de seu site movido a Django. Você pode ler mais sobre URLs em [Despachante de URL](https://docs.djangoproject.com/pt-br/5.0/topics/http/urls/).
- `mysite/asgi.py`: um ponto de integração para servidores web compatíveis com ASGI usado para servir seu projeto. Veja [Como fazer o deploy com ASGI](https://docs.djangoproject.com/pt-br/5.0/howto/deployment/asgi/) para mais detalhes.
- `mysite/wsgi.py`: um ponto de integração para servidores web compatíveis com WSGI usado para servir seu projeto. Veja [Como implementar com WSGI](https://docs.djangoproject.com/pt-br/5.0/howto/deployment/wsgi/) para mais detalhes.

```
python manage.py runserver
```

## Criando uma aplicação

```
python manage.py startapp polls
```

1 - criar a viwer

``` python
from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
]
```

 2 -  Para chamar a view, nós temos que mapear a URL - e para isto nós precisamos de uma URLconf. - criar arquivo

``` python
from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
]
```


3 - O próximo passo é apontar na raiz da URLconf

``` python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("polls/", include("polls.urls")),
    path("admin/", admin.site.urls),
]
```


## Path
A função [`path()`](https://docs.djangoproject.com/pt-br/5.0/ref/urls/#django.urls.path "django.urls.path") são passado quatro argumentos, dois obrigatórios: `route` e `view`, e dois opcionais: `kwargs`, e `name`. Neste ponto, vale a pena revisar para o que estes argumentos servem.

### Path: router

`route` é uma string contento uma descrição de uma URL.  Django começa pela primeira descrição, e vai descendo a lista, comparando a URL requisitada com cada descrição até que encontre uma que combine.

exemplo :  `https://www.example.com/myapp/`, o URLconf irá procurar por `myapp/`. Em uma requisição para

### path(): view

Quando o Django encontra uma descrição que combina, chama a função view especificada com um objeto [`HttpRequest`](https://docs.djangoproject.com/pt-br/5.0/ref/request-response/#django.http.HttpRequest "django.http.HttpRequest") como primeiro argumento e qualquer valor “capturado” da rota como argumentos keyword. Daremos um exemplo sobre isso logo.

### path(): name

Nomear sua URL permite que você referencie ela de forma inequívoca de qualquer lugar no Django especialmente nos templates. Este poderoso recurso permite que você faça alterações globais nos padrões de URL de seu projeto enquanto modifica um único arquivo.

