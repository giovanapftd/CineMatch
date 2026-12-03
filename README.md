# CineMatch

O CineMatch é um sistema de recomendação de filmes, séries e documentários. A pessoa pode navegar pelo catálogo, filtrar por gênero e descrever em português o que gostaria de assistir.

## O que o sistema faz

- Exibe uma seleção inicial de filmes e séries e permite consultar o catálogo completo.
- Filtra filmes por gênero e duração máxima.
- Filtra séries por gênero e quantidade mínima de episódios.
- Apresenta filmes e séries em seções separadas quando a pessoa escolhe um gênero.
- Reúne documentários em formato de filme ou série.
- Aceita pedidos em linguagem natural, como “filme de ação até 2 horas”, “série de drama com pelo menos 8 episódios” e “documentário”.

A busca em linguagem natural identifica os gêneros cadastrados, o tipo de conteúdo, a duração em horas ou minutos e a quantidade mínima de episódios. Ela usa padrões e termos reconhecidos pelo sistema; pedidos sem critérios identificáveis recebem uma orientação para a pessoa tentar novamente.

## Tecnologias

- **Python e Flask:** interface entre as páginas e o catálogo.
- **Prolog e PySwip:** fatos e regras usados para consultar e filtrar filmes e séries.
- **HTML, CSS e JavaScript:** páginas, estilos e interações do site.

O catálogo está em `catálogo-regras.pl`. Entre as regras usadas estão `filme_ate/6`, para limitar filmes por duração, e `serie_com_minimo/6`, para filtrar séries pela quantidade mínima de episódios.

O arquivo Prolog contém 380 fatos de filmes e 190 fatos de séries. Os endereços dos pôsteres ficam em `dados/poster.json`.

## Como os componentes trabalham juntos

1. A pessoa acessa uma página ou envia um pedido pelo formulário de busca.
2. O Flask recebe a solicitação. Na busca em linguagem natural, o Python identifica os termos e filtros reconhecidos.
3. O PySwip consulta os fatos e as regras do arquivo Prolog para obter os resultados.
4. A aplicação associa os resultados aos endereços dos pôsteres e os apresenta nos templates HTML.

## Estrutura do projeto

```
CineMatch/
├── app.py                 # Aplicação Flask, consultas Prolog e busca em linguagem natural
├── catálogo-regras.pl     # Fatos do catálogo e regras Prolog
├── index.html             # Redirecionamento inicial; execute o site pelo Flask
├── dados/
│   └── poster.json        # Endereços dos pôsteres
├── templates/             # Páginas HTML renderizadas pelo Flask
├── style/
│   └── style.css          # Estilos do site
├── js/
│   └── script.js          # Interações do navegador
├── font/                  # Fonte local do projeto
├── img/                   # Imagens locais, incluindo o favicon
└── LICENSE                # Licença do projeto
```

## Requisitos

- Python 3
- SWI-Prolog instalado no computador
- Pacotes Python Flask e PySwip
- Navegador atualizado

O PySwip conecta o Python ao SWI-Prolog, então os dois precisam estar instalados para executar a aplicação.

## Instalação e execução no Linux

No Ubuntu ou em uma distribuição baseada em Debian, instale o Python, o ambiente virtual e o SWI-Prolog:

```bash
sudo apt update
sudo apt install python3 python3-venv swi-prolog
```

No terminal, dentro da pasta do projeto, crie e ative o ambiente virtual e instale as dependências:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install Flask pyswip
```

Inicie o servidor:

```bash
python app.py
```

Abra `http://127.0.0.1:5000` no navegador. Para encerrar o servidor, pressione `Ctrl+C` no terminal.

Em outro sistema operacional, instale o Python e uma versão compatível do SWI-Prolog antes de instalar os pacotes Python e iniciar `app.py`.

No PowerShell do Windows, depois de instalar o Python e o SWI-Prolog:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install Flask pyswip
python app.py
```

Depois, abra `http://127.0.0.1:5000` no navegador.

## Declaração de uso de inteligência artificial

Eu solicitei a ajuda do ChatGPT no desenvolvimento do front-end do CineMatch, incluindo a estrutura das páginas HTML e a apresentação visual em CSS. Também pedi ajuda para escrever este README, adicionar os pôsteres de filmes, séries e documentários e montar as listas de títulos no arquivo `catálogo-regras.pl`. A aplicação integra essas partes com Python/Flask e as regras do sistema especialista em Prolog.