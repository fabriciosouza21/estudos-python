
## Customize the admin form

a forma mais simples é registrando o proprio objeto  

``` python
admin.site.register(Question)
```

é possivel adicionar uma classe tornando mais flexivel , bem mais customizado, abaixo tem a uma classe utilizando o atributo fields para adicionar os campos


``` python
from django.contrib import admin

from .models import Question


class QuestionAdmin(admin.ModelAdmin):
    fields = ["pub_date", "question_text"]


admin.site.register(Question, QuestionAdmin)
```

é possivel dividir o formulario por fieldsets 

``` python
from django.contrib import admin

from .models import Question


class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"]}),
    ]


admin.site.register(Question, QuestionAdmin)
 ```

### objetos relacionados

agregando a Choice na propria questão, utilizando o inlines

 ``` python
 from django.contrib import admin

from .models import Choice, Question


class ChoiceInline(admin.StackedInline):
    model = Choice
    extra = 3


class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"], "classes": ["collapse"]}),
    ]
    inlines = [ChoiceInline]


admin.site.register(Question, QuestionAdmin) 
 ```

o Django oferece algumas configurações de apresentação dos inline

- StackedInline - os campos vão aparece como uma listam 
	![[Pasted image 20240324125636.png]]
- TabularInline
	![[Pasted image 20240324125649.png]]

## Personalizada a lista de alterações do administrador

**Por padrão, o Django exibe o `str()` de cada objeto.**

exibição por campos inidividuais, utilizando o atributo list_display no modelo do admin class

 ``` python
 list_display = ["question_text", "pub_date", "was_published_recently"]
  ```


### Decorado 

decorando display para customizar campos de apresentações,  por padrão, o nome do método,

```  python
from django.contrib import admin


class Question(models.Model):
    # ...
    @admin.display(
        boolean=True,
        ordering="pub_date",
        description="Published recently?",
    )
    def was_published_recently(self):
        now = timezone.now()
        return now - datetime.timedelta(days=1) <= self.pub_date <= now
```

filtros no admin 

  ```  python
  list_filter = ["pub_date"]
  ```
![[Pasted image 20240324131219.png]]



Agora também é um bom momento para observar que as listas de alterações oferecem paginação gratuita. O padrão é exibir 100 itens por página.  Change list pagination, search boxes, filters, date-hierarchies, and column-header-ordering  todos trabalham juntos como você acha que deveriam.

### Customizing your _project’s_ templates
trampo de demais, quando houver necessidade estuda isso