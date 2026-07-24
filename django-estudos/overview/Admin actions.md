

> [!NOTE] Warning
> A ação "delete selected objects" (excluir objetos selecionados) usa QuerySet.delete() por motivos de eficiência, o que tem uma ressalva importante: o método delete() do seu modelo não será chamado.  
  
Se desejar substituir esse comportamento, você pode substituir ModelAdmin.delete_queryset() ou escrever uma ação personalizada que faça a exclusão da maneira que preferir - por exemplo, chamando Model.delete() para cada um dos itens selecionados.  
  
Para obter mais informações sobre a exclusão em massa, consulte a documentação sobre exclusão de objetos.


## Escrevendo uma ação 

Primeiro, precisamos escrever uma função que é chamada quando a ação é acionado pelo administrador. Funções de ação são funções regulares que tomam três argumentos:

- A corrente ModelAdmin
- Um HttpRequest representando a solicitação atual,
- A QuerySet contendo o conjunto de objetos selecionados pelo usuário.

 ``` python
@admin.action(description="Mark selected stories as published")
def make_published(modeladmin, request, queryset):
    queryset.update(status="p")
 ```


> [!NOTE] Note
> Para obter o melhor desempenho, estamos usando o método de atualização do queryset. Outros tipos de ações podem precisar lidar com cada objeto individualmente; nesses casos, iteraríamos sobre o queryset: 
> 
> 

``` python
for obj in queryset:
    do_something_with(obj)
```

## admin model

``` python
class QuestionAdmin(admin.ModelAdmin):

	list_display = ["question_text", "pub_date", "was_published_recently", "status"]

	fieldsets = [

		(None, {"fields": ["question_text"]}),
		
		("Date information", {"fields": ["pub_date","status"]}),
		
		]

	inlines = [ChoiceInline]

	list_filter = ["pub_date"]

	search_fields = ["question_text"]

	actions = [make_published]

admin.site.register(Question, QuestionAdmin)
```