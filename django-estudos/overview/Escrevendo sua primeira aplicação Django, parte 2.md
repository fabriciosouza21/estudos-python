configuração do [`INSTALLED_APPS`](https://docs.djangoproject.com/pt-br/5.0/ref/settings/#std-setting-INSTALLED_APPS) na parte superior do arquivo. Ela possui os nomes de todas as aplicações Django ativas para essa instância do Django. Aplicações podem ser usadas em múltiplos projetos, e você pode empacotá-las e distribuí-las para uso por outros em seus projetos.

Estas aplicações são incluídas por padrão como uma conveniência para o caso comum.

```
python manage.py migrate
```

##  Criando modelos

Cada modelo é representado por uma classe derivada da classe [`django.db.models.Model`](https://docs.djangoproject.com/pt-br/5.0/ref/models/instances/#django.db.models.Model "django.db.models.Model"). Cada modelo possui alguns atributos de classe, as quais por sua vez representa um campo do banco de dados no modelo.

Cada campo é representado por uma instância de uma classe [`Field`](https://docs.djangoproject.com/pt-br/5.0/ref/models/fields/#django.db.models.Field "django.db.models.Field") – por exemplo, [`CharField`](https://docs.djangoproject.com/pt-br/5.0/ref/models/fields/#django.db.models.CharField "django.db.models.CharField") para campos do tipo caractere e [`DateTimeField`](https://docs.djangoproject.com/pt-br/5.0/ref/models/fields/#django.db.models.DateTimeField "django.db.models.DateTimeField") para data/hora. Isto diz ao Django qual tipo de dado cada campo contém.

O nome de cada instância [`Field`](https://docs.djangoproject.com/pt-br/5.0/ref/models/fields/#django.db.models.Field "django.db.models.Field") (por exemplo `question_text` ou `pub_date`) é o nome do campo, em formato amigável para a máquina. Você irá usar este valor no seu código Python, e seu banco de dados irá usá-lo como nome de coluna.

> Aplicações Django são “plugáveis”: Você pode usar uma aplicação em múltiplos projetos, e você pode distribuir aplicações, porque elas não precisam ser atreladas a uma determinada instalação do Django.


**incluir a aplicação no nosso projeto, precisamos adicionar a referência à classe de configuração da aplicação na configuração [`INSTALLED_APPS`](https://docs.djangoproject.com/pt-br/5.0/ref/settings/#std-setting-INSTALLED_APPS)**

```
python manage.py makemigrations polls
```

Ao executar `makemigrations`, você está dizendo ao Django que você fez algumas mudanças em seus modelos (neste caso, você fez novas modificações) e que você gostaria que as alterações sejam armazenadas como uma _migração_.

-  Os nomes das tabelas são gerados automaticamente combinando o nome da aplicação (`polls`) e o nome em minúsculas do modelo – `question` e `choice`. (Você pode alterar esse comportamento.)
- Por convenção, o Django adiciona `"_id"` ao nome do campo de uma chave estrangeira. (Sim, você pode alterar isso, como quiser.)
- O comando sqlmigrate na verdade não executa a migração no seu banco de dados - em vez disso, ele imprime na tela para que você possa ver qual SQL o Django acha que é necessário. É útil para verificar o que o Django vai fazer ou se você tem administradores de banco de dados que exigem scripts SQL para mudanças

## Migrate 

O comando [`migrate`](https://docs.djangoproject.com/pt-br/5.0/ref/django-admin/#django-admin-migrate) pega todas as migrações que ainda não foram aplicadas (Django rastreia quais foram aplicadas usando uma tabela especial em seu banco de dados chamada `django_migrations`) e aplica elas no seu banco de dados - essencialmente, sincronizando as alterações feitas aos seus modelos com o esquema no banco de dados.

- Mude seus modelos (em `models.py`).
- Rode [`python manage.py makemigrations`](https://docs.djangoproject.com/pt-br/5.0/ref/django-admin/#django-admin-makemigrations) para criar migrações para suas modificações
- Rode [`python manage.py migrate`](https://docs.djangoproject.com/pt-br/5.0/ref/django-admin/#django-admin-migrate) para aplicar suas modificações no banco de dados.

##  Brincando com a API
1 abri o shell
```
python manage.py shell
```

2 - importar os modelos

``` python
>>> from polls.models import Choice, Question  # Import the model classes we just wrote.

# No questions are in the system yet.
>>> Question.objects.all()
<QuerySet []>

# Create a new Question.
# Support for time zones is enabled in the default settings file, so
# Django expects a datetime with tzinfo for pub_date. Use timezone.now()
# instead of datetime.datetime.now() and it will do the right thing.
>>> from django.utils import timezone
>>> q = Question(question_text="What's new?", pub_date=timezone.now())

# Save the object into the database. You have to call save() explicitly.
>>> q.save()

# Now it has an ID.
>>> q.id
1

# Access model field values via Python attributes.
>>> q.question_text
"What's new?"
>>> q.pub_date
datetime.datetime(2012, 2, 26, 13, 0, 0, 775217, tzinfo=datetime.timezone.utc)

# Change values by changing the attributes, then calling save().
>>> q.question_text = "What's up?"
>>> q.save()

# objects.all() displays all the questions in the database.
>>> Question.objects.all()
<QuerySet [<Question: Question object (1)>]>
```


É importante adicionar métodos [`__str__()`](https://docs.djangoproject.com/pt-br/5.0/ref/models/instances/#django.db.models.Model.__str__ "django.db.models.Model.__str__") aos seus modelos, não apenas para sua própria conveniência quando estiver lidando com o prompt interativo, mas também porque representações de objetos são usadas por todo interface administrativa gerada automaticamente pelo Django.

## model py ajuste 

``` python
from django.db import models


class Question(models.Model):
    # ...
    def __str__(self):
        return self.question_text


class Choice(models.Model):
    # ...
    def __str__(self):
        return self.choice_text
```


``` python
import datetime

from django.db import models
from django.utils import timezone


class Question(models.Model):
    # ...
    def was_published_recently(self):
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)
```


## script

``` python
>>> from polls.models import Choice, Question

# Make sure our __str__() addition worked.
>>> Question.objects.all()
<QuerySet [<Question: What's up?>]>

# Django provides a rich database lookup API that's entirely driven by
# keyword arguments.
>>> Question.objects.filter(id=1)
<QuerySet [<Question: What's up?>]>
>>> Question.objects.filter(question_text__startswith="What")
<QuerySet [<Question: What's up?>]>

# Get the question that was published this year.
>>> from django.utils import timezone
>>> current_year = timezone.now().year
>>> Question.objects.get(pub_date__year=current_year)
<Question: What's up?>

# Request an ID that doesn't exist, this will raise an exception.
>>> Question.objects.get(id=2)
Traceback (most recent call last):
    ...
DoesNotExist: Question matching query does not exist.

# Lookup by a primary key is the most common case, so Django provides a
# shortcut for primary-key exact lookups.
# The following is identical to Question.objects.get(id=1).
>>> Question.objects.get(pk=1)
<Question: What's up?>

# Make sure our custom method worked.
>>> q = Question.objects.get(pk=1)
>>> q.was_published_recently()
True

# Give the Question a couple of Choices. The create call constructs a new
# Choice object, does the INSERT statement, adds the choice to the set
# of available choices and returns the new Choice object. Django creates
# a set to hold the "other side" of a ForeignKey relation
# (e.g. a question's choice) which can be accessed via the API.
>>> q = Question.objects.get(pk=1)

# Display any choices from the related object set -- none so far.
>>> q.choice_set.all()
<QuerySet []>

# **Create three choices.**
>>> q.choice_set.create(choice_text="Not much", votes=0)
<Choice: Not much>
>>> q.choice_set.create(choice_text="The sky", votes=0)
<Choice: The sky>
>>> c = q.choice_set.create(choice_text="Just hacking again", votes=0)

# Choice objects have API access to their related Question objects.
>>> c.question
<Question: What's up?>

# And vice versa: Question objects get access to Choice objects.
>>> q.choice_set.all()
<QuerySet [<Choice: Not much>, <Choice: The sky>, <Choice: Just hacking again>]>
>>> q.choice_set.count()
3

# The API automatically follows relationships as far as you need.
# Use double underscores to separate relationships.
# This works as many levels deep as you want; there's no limit.
# Find all Choices for any question whose pub_date is in this year
# (reusing the 'current_year' variable we created above).
>>> Choice.objects.filter(question__pub_date__year=current_year)
<QuerySet [<Choice: Not much>, <Choice: The sky>, <Choice: Just hacking again>]>

# Let's delete one of the choices. Use delete() for that.
>>> c = q.choice_set.filter(choice_text__startswith="Just hacking")
>>> c.delete()
```


## Admin

precisamos registra as tabelas no admin 

polls/admin

``` python
from django.contrib import admin

from .models import Question

admin.site.register(Question)
```

- O formulário é gerado automaticamente para o modelo `Question`.
-  Os diferentes tipos de campos ([`DateTimeField`](https://docs.djangoproject.com/pt-br/5.0/ref/models/fields/#django.db.models.DateTimeField "django.db.models.DateTimeField"), [`CharField`](https://docs.djangoproject.com/pt-br/5.0/ref/models/fields/#django.db.models.CharField "django.db.models.CharField")) correspondem aos respectivos componentes HTML de inserção. Cada tipo de campo sabe como se exibir no site de administração do Django.
-