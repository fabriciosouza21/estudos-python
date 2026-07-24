
# paginas staticas


## padronização para arquivos staticicos 

A configuração STATICFILES_FINDERS do Django contém uma lista de finders que sabem como descobrir arquivos estáticos de várias fontes. Um dos padrões é o AppDirectoriesFinder, que procura um subdiretório "estático" em cada um dos INSTALLED_APPS, como o das enquetes que acabamos de criar. O site de administração usa a mesma estrutura de diretório para seus arquivos estáticos.


> [!NOTE] Static file namespacing
> Assim como os templates, nós podemos nos safar colocando nossos arquivos estáticos diretamente em polls/static (ao invés de criar outro subdiretório polls), mas isso seria uma má ideia. O Django escolherá o primeiro arquivo estático que encontrar com o mesmo nome, e se você tiver um arquivo estático com o mesmo nome em uma aplicação diferente, o Django não será capaz de distinguir entre eles. Nós precisamos ser capazes de apontar o Django para o arquivo certo, e a melhor maneira de garantir isso é através do namespacing. Ou seja, colocando esses arquivos estáticos dentro de outro diretório com o nome da própria aplicação.


## aplicando os style

``` html
{% load static %}

<link rel="stylesheet" href="{% static 'polls/style.css' %}">
```


> [!NOTE] Warning
> A tag de template {% static %} não está disponível para uso em arquivos estáticos que não são gerados pelo Django, como sua folha de estilo. Você deve sempre usar caminhos relativos para ligar seus arquivos estáticos entre si, porque então você pode mudar STATIC_URL (usado pela tag de template static para gerar suas URLs) sem ter que modificar um monte de caminhos em seus arquivos estáticos também.


## images 

Em seguida, criaremos um subdiretório para imagens. Crie um subdiretório de imagens no diretório polls/static/polls/. Dentro desse diretório, adicione qualquer arquivo de imagem que você queira usar como plano de fundo. Para os fins deste tutorial, estamos usando um arquivo chamado background.png, que terá o caminho completo polls/static/polls/images/background.png.