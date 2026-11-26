"""
Teste de sistema (caixa-preta, ponta a ponta) do Sistema de Matrícula.

Instalação (uma vez):
    pip install pytest pytest-playwright
    playwright install chromium

Execução:
    pytest teste_sistema.py -v                       # build correto: tudo deve passar
    pytest teste_sistema.py -v --headed --slowmo 700 # para a apresentação (navegador visível)
    BUG=1 pytest teste_sistema.py -v                 # build com defeitos: alguns testes devem FALHAR
    (no Windows PowerShell:  $env:BUG=1; pytest teste_sistema.py -v)
"""
import os
from pathlib import Path

from playwright.sync_api import Page, expect

ARQUIVO = Path(__file__).parent / "sistema_matricula.html"
URL = ARQUIVO.resolve().as_uri() + ("?bug=1" if os.getenv("BUG") else "")


def entrar(page: Page, usuario="aluno", senha="1234"):
    page.goto(URL)
    page.get_by_test_id("usuario").fill(usuario)
    page.get_by_test_id("senha").fill(senha)
    page.get_by_test_id("btn-entrar").click()


# ST-01 -------------------------------------------------------------
def test_st01_login_valido(page: Page):
    entrar(page)
    expect(page.get_by_test_id("boas-vindas")).to_have_text("Olá, aluno")


# ST-02 -------------------------------------------------------------
def test_st02_login_invalido(page: Page):
    entrar(page, senha="errada")
    expect(page.get_by_test_id("msg-login")).to_have_text("Usuário ou senha inválidos.")
    expect(page.get_by_test_id("boas-vindas")).not_to_be_visible()


# ST-03 -------------------------------------------------------------
def test_st03_busca_de_disciplina(page: Page):
    entrar(page)
    page.get_by_test_id("busca").fill("banco")
    expect(page.get_by_test_id("linha-BDD301")).to_be_visible()
    expect(page.get_by_test_id("linha-ESW201")).not_to_be_visible()


# ST-04 -------------------------------------------------------------
def test_st04_busca_sem_resultado(page: Page):
    entrar(page)
    page.get_by_test_id("busca").fill("xyz inexistente")
    expect(page.get_by_test_id("sem-resultado")).to_be_visible()


# ST-05 -------------------------------------------------------------
def test_st05_matricula_com_sucesso(page: Page):
    entrar(page)
    expect(page.get_by_test_id("vagas-QSC101")).to_have_text("2")
    page.get_by_test_id("btn-matricular-QSC101").click()
    expect(page.get_by_test_id("msg-matricula")).to_contain_text("Matrícula confirmada")
    expect(page.get_by_test_id("vagas-QSC101")).to_have_text("1")
    expect(page.get_by_test_id("minhas-matriculas")).to_contain_text("QSC101")


# ST-06 -------------------------------------------------------------
def test_st06_disciplina_sem_vagas(page: Page):
    entrar(page)
    page.get_by_test_id("btn-matricular-CAL202").click()
    expect(page.get_by_test_id("msg-matricula")).to_contain_text("não tem mais vagas")
    expect(page.get_by_test_id("vagas-CAL202")).to_have_text("0")  # não pode ficar negativo


# ST-07 -------------------------------------------------------------
def test_st07_matricula_duplicada(page: Page):
    entrar(page)
    page.get_by_test_id("btn-matricular-ESW201").click()
    page.get_by_test_id("btn-matricular-ESW201").click()
    expect(page.get_by_test_id("msg-matricula")).to_contain_text("já está matriculado")
    expect(page.get_by_test_id("vagas-ESW201")).to_have_text("29")  # só uma vaga consumida


# ST-08 : fluxo ponta a ponta do slide 8 ------------------------------
def test_st08_fluxo_completo(page: Page):
    entrar(page)                                              # login
    page.get_by_test_id("busca").fill("qualidade")            # busca a disciplina
    page.get_by_test_id("btn-matricular-QSC101").click()      # realiza a matrícula
    expect(page.get_by_test_id("msg-matricula")).to_contain_text(
        "E-mail de confirmação enviado")                      # recebe a confirmação
    page.get_by_test_id("btn-sair").click()                   # logout
    expect(page.get_by_test_id("btn-entrar")).to_be_visible()
