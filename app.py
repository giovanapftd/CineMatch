'''CASO EU ESQUECER DE ALGO, VER NO MATERIAL DO PROFESSOR'''

import json
from pathlib import Path
import random

from flask import Flask, redirect, render_template, request, send_from_directory
from pyswip import Prolog


pasta_projeto = Path(__file__).resolve().parent
arquivo_catalogo = pasta_projeto / "catálogo-regras.pl"

app = Flask(__name__)

prolog = Prolog()
prolog.consult(str(arquivo_catalogo))





generos = {
    "acao": "Ação",
    "aventura": "Aventura",
    "animacao": "Animação",
    "comedia": "Comédia",
    "crime": "Crime",
    "documentario": "Documentário",
    "drama": "Drama",
    "ficcao_cientifica": "Ficção científica",
    "guerra": "Guerra",
    "misterio": "Mistério",
    "musical": "Musical",
    "romance": "Romance",
    "suspense": "Suspense",
    "terror": "Terror",
    "esporte": "Esporte",
    "policial": "Policial",
    "familia": "Família",
    "reality_show": "Reality show",
    "thriller_psicologico": "Thriller psicológico",
}





''' Poster dos Filmes e Séries em Destaque '''
destaque_filmes = (
    ("duro_de_matar", "https://image.tmdb.org/t/p/w500/1NnCbaFaWgHczKjH5Eii46VmpPp.jpg"),
    ("matrix", "https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg"),
    ("toy_story", "https://image.tmdb.org/t/p/w500/uXDfjJbdP4ijW5hWSBrPrlKpxab.jpg"),
)

destaque_series = (
    ("reacher", "https://static.tvmaze.com/uploads/images/original_untouched/636/1591350.jpg"),
    ("the_boys", "https://static.tvmaze.com/uploads/images/original_untouched/619/1547768.jpg"),
    ("the_mandalorian", "https://static.tvmaze.com/uploads/images/original_untouched/501/1253498.jpg"),
)




with open(pasta_projeto / "dados" / "poster.json", encoding="utf-8") as arquivo_posters:
    posters = json.load(arquivo_posters)


def texto_prolog(valor):
    if isinstance(valor, bytes):
        return valor.decode("utf-8")
    return str(valor)


def carregar_filme(i, poster):
    consulta = (
        f"catalogo_filme({i}, Titulo, Genero, Duracao, Resumo)"
    )
    resultado = next(prolog.query(consulta, maxresult=1), None)

    if resultado is None:
        return None

    genero = texto_prolog(resultado["Genero"])
    return {
        "titulo": texto_prolog(resultado["Titulo"]),
        "genero": generos.get(genero, genero),
        "duracao": int(resultado["Duracao"]),
        "resumo": texto_prolog(resultado["Resumo"]),
        "poster": poster,
    }


def preparar_filme(resposta):
    i = texto_prolog(resposta["Id"])
    genero = texto_prolog(resposta["Genero"])

    return {
        "titulo": texto_prolog(resposta["Titulo"]),
        "genero": generos.get(genero, genero),
        "duracao": int(resposta["Duracao"]),
        "resumo": texto_prolog(resposta["Resumo"]),
        "poster": posters.get(i),
    }


def buscar_filmes(genero=None, duracao_maxima=None):
    '''Consulta os Fatos (SEPARADOS COM VIRGULA)'''
    consulta_base = "catalogo_filme(Id, Titulo, Genero, Duracao, Resumo)"

    if duracao_maxima is not None:
        consulta = (
            f"filme_ate(Genero, {duracao_maxima}, "
            "Id, Titulo, Duracao, Resumo)"
        )
        if genero:
            consulta += f", Genero = {genero}"
        filmes = [preparar_filme(resposta) for resposta in prolog.query(consulta)]
        if genero is None:
            random.shuffle(filmes)
            return filmes[:25]
        return filmes

    if genero:
        ''' LISTA FECHADA (Gêneros) '''
        consulta = f"{consulta_base}, Genero = {genero}"
        respostas = prolog.query(consulta)
        return [preparar_filme(resposta) for resposta in respostas]

    filmes = [preparar_filme(resposta) for resposta in prolog.query(consulta_base)]
    random.shuffle(filmes)
    return filmes[:25]


def carregar_serie(i, poster):
    consulta = (
        f"catalogo_serie({i}, Titulo, Genero, Episodios, Resumo)"
    )
    resultado = next(prolog.query(consulta, maxresult=1), None)

    if resultado is None:
        return None

    genero = texto_prolog(resultado["Genero"])
    return {
        "titulo": texto_prolog(resultado["Titulo"]),
        "genero": generos.get(genero, genero),
        "episodios": int(resultado["Episodios"]),
        "resumo": texto_prolog(resultado["Resumo"]),
        "poster": poster,
    }


def preparar_serie(resposta):
    i = texto_prolog(resposta["Id"])
    genero = texto_prolog(resposta["Genero"])

    return {
        "titulo": texto_prolog(resposta["Titulo"]),
        "genero": generos.get(genero, genero),
        "episodios": int(resposta["Episodios"]),
        "resumo": texto_prolog(resposta["Resumo"]),
        "poster": posters.get(i),
    }


def buscar_series(genero=None, episodios_minimos=None):
    consulta_base = "catalogo_serie(Id, Titulo, Genero, Episodios, Resumo)"

    if episodios_minimos is not None:
        consulta = (
            f"serie_com_minimo(Genero, {episodios_minimos}, "
            "Id, Titulo, Episodios, Resumo)"
        )
        if genero:
            consulta += f", Genero = {genero}"
        series = [preparar_serie(resposta) for resposta in prolog.query(consulta)]
        if genero is None:
            random.shuffle(series)
            return series[:25]
        return series

    if genero:
        consulta = f"{consulta_base}, Genero = {genero}"
        respostas = prolog.query(consulta)
        return [preparar_serie(resposta) for resposta in respostas]

    series = [preparar_serie(resposta) for resposta in prolog.query(consulta_base)]
    random.shuffle(series)
    return series[:25]





''' Carregar os Filmes e Séries '''
@app.get("/")
@app.get("/inicio.html")
def inicio():
    filmes = [
        carregar_filme(i, poster)
        for i, poster in destaque_filmes
    ]
    series = [
        carregar_serie(i, poster)
        for i, poster in destaque_series
    ]

    return render_template(
        "inicio.html",
        filmes_destaque=[filme for filme in filmes if filme is not None],
        series_destaque=[serie for serie in series if serie is not None],
    )


@app.get("/filmes.html")
def filmes():
    genero = request.args.get("genero", "").strip().lower()
    if genero not in generos:
        genero = ""

    duracao_parametro = request.args.get("duracao_maxima")
    duracao_maxima = None
    if duracao_parametro:
        try:
            duracao_maxima = int(duracao_parametro)
        except ValueError:
            duracao_maxima = None
        if duracao_maxima is not None and not 60 <= duracao_maxima <= 210:
            duracao_maxima = None

    return render_template(
        "filmes.html",
        filmes=buscar_filmes(
            genero=genero or None,
            duracao_maxima=duracao_maxima,
        ),
        generos=generos,
        genero_selecionado=genero,
        nome_genero=generos.get(genero, ""),
        duracao_visual=duracao_maxima if duracao_maxima is not None else 210,
        duracao_selecionada=duracao_maxima is not None,
    )





'''LOCALIZA AS PASTAS DO PROJETO'''
@app.get("/series.html")
def series():
    genero = request.args.get("genero", "").strip().lower()
    if genero not in generos:
        genero = ""

    episodios_parametro = request.args.get("episodios_minimos")
    episodios_minimos = None
    if episodios_parametro:
        try:
            episodios_minimos = int(episodios_parametro)
        except ValueError:
            episodios_minimos = None
        if episodios_minimos is not None and not 6 <= episodios_minimos <= 24:
            episodios_minimos = None

    return render_template(
        "series.html",
        series=buscar_series(
            genero=genero or None,
            episodios_minimos=episodios_minimos,
        ),
        generos=generos,
        genero_selecionado=genero,
        nome_genero=generos.get(genero, ""),
        episodios_visual=episodios_minimos if episodios_minimos is not None else 6,
        episodios_selecionados=episodios_minimos is not None,
    )


@app.get("/genero.html")
def pagina_genero():
    genero = request.args.get("genero", "").strip().lower()
    if genero not in generos:
        return redirect("/inicio.html")

    filmes = buscar_filmes(genero=genero)
    series = buscar_series(genero=genero)

    return render_template(
        "genero.html",
        nome_genero=generos[genero],
        filmes=filmes,
        series=series,
    )


@app.get("/documentarios.html")
def documentarios():
    filmes = buscar_filmes(genero="documentario")
    series = buscar_series(genero="documentario")
    documentarios = [
        {**filme, "formato": "Filme"}
        for filme in filmes
    ] + [
        {**serie, "formato": "Série"}
        for serie in series
    ]

    return render_template(
        "documentarios.html",
        documentarios=documentarios,
        quantidade_filmes=len(filmes),
        quantidade_series=len(series),
    )


@app.get("/style/<path:nome_arquivo>")
def estilos(nome_arquivo):
    return send_from_directory(pasta_projeto / "style", nome_arquivo)


@app.get("/font/<path:nome_arquivo>")
def fontes(nome_arquivo):
    return send_from_directory(pasta_projeto / "font", nome_arquivo)


@app.get("/js/<path:nome_arquivo>")
def arquivos_javascript(nome_arquivo):
    return send_from_directory(pasta_projeto / "js", nome_arquivo)


@app.get("/img/<path:nome_arquivo>")
def imagens_locais(nome_arquivo):
    return send_from_directory(pasta_projeto / "img", nome_arquivo)




if __name__ == "__main__":
    app.run(debug=True)
