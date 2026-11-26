# Teste de Sistema e Testes Manuais: Sistema de Matrícula

Demonstração prática da disciplina **Qualidade de Sistemas Computacionais**.

O projeto mostra, em um sistema simples de matrícula de alunos:

- **Teste manual**: casos de teste executados por uma pessoa, passo a passo.
- **Teste de sistema automatizado**: o mesmo fluxo executado por script, de ponta a ponta, com caixa-preta, usando o navegador de verdade.
- **Detecção de defeitos**: um modo com falhas propositais mostra os testes falhando.

**Integrantes do grupo:** Bruna Rafaela Böch, Lucas Veiga Aguilera Stivenson, Murilo Moutinho da Silva, Rafael da Silva Steffen e Yasmin da Silveira Mari.

---

## Conteúdo do repositório

| Arquivo | Descrição |
|---|---|
| `sistema_matricula.html` | Sistema em teste (HTML + JavaScript, sem instalação) |
| `teste_sistema.py` | 8 testes de sistema automatizados (pytest + Playwright) |
| `README.md` | Este guia |

## Sobre o sistema em teste

Fluxo do cenário: **login → busca de disciplina → matrícula → mensagem de confirmação por e-mail → logout**.

- Usuário de teste: `aluno`
- Senha de teste: `1234`
- Disciplinas: QSC101 (2 vagas), ESW201 (30), BDD301 (15), CAL202 (**0 vagas**)

### Modo com defeitos (`?bug=1`)

Ao acrescentar `?bug=1` no endereço, o sistema passa a ter dois defeitos propositais:

1. Permite matrícula em disciplina **sem vagas** (a vaga fica negativa).
2. Permite **matrícula duplicada** na mesma disciplina.

---

## Casos de teste manuais

| ID | Cenário | Passos | Resultado esperado |
|---|---|---|---|
| CT-01 | Login válido | Usuário `aluno`, senha `1234`, clicar em Entrar | Tela de matrícula com "Olá, aluno" |
| CT-02 | Login inválido | Senha `errada`, clicar em Entrar | Mensagem "Usuário ou senha inválidos." |
| CT-03 | Busca com resultado | Digitar "banco" na busca | Apenas Banco de Dados aparece |
| CT-04 | Busca sem resultado | Digitar "xyz" na busca | Mensagem de nenhuma disciplina encontrada |
| CT-05 | Matrícula com sucesso | Clicar em Matricular em QSC101 | Mensagem de confirmação com e-mail; vagas 2 → 1; disciplina em "Minhas matrículas" |
| CT-06 | Disciplina sem vagas | Clicar em Matricular em CAL202 | Mensagem de erro; vagas continuam 0 |
| CT-07 | Matrícula duplicada | Clicar duas vezes em Matricular em ESW201 | Mensagem de erro; vagas 30 → 29 (apenas uma) |
| CT-08 | Fluxo ponta a ponta | Login → busca → matrícula → logout | Fluxo completo sem erros |

Os testes automatizados `ST-01` a `ST-08` em `teste_sistema.py` correspondem a `CT-01` a `CT-08`.

---

## Requisitos

- **Python 3.9 ou superior**
- **Git** (para clonar o repositório)
- Conexão com a internet na primeira instalação (para baixar as dependências e o navegador de teste)

Clone o repositório e entre na pasta (vale para qualquer sistema):

```bash
git clone https://github.com/brunaboch/teste-manual-e-de-sistema
cd teste-manual-e-de-sistema
```

---

## Como rodar

Escolha o seu sistema operacional.

### macOS

```bash
# 1. Criar e ativar o ambiente virtual
python3 -m venv venv
source venv/bin/activate

# 2. Instalar as dependências
pip install pytest pytest-playwright
playwright install chromium

# 3. Rodar os testes (build correto: todos devem passar)
pytest teste_sistema.py -v

# 4. Rodar com o navegador visível, em câmera lenta (para apresentação)
pytest teste_sistema.py -v --headed --slowmo 700

# 5. Rodar contra o build com defeitos (ST-06 e ST-07 devem falhar)
BUG=1 pytest teste_sistema.py -v --headed --slowmo 700

# 6. Abrir o sistema para o teste manual
open sistema_matricula.html
```

### Linux (Ubuntu/Debian)

Se o Python ainda não tiver o módulo de ambientes virtuais:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

Depois:

```bash
# 1. Criar e ativar o ambiente virtual
python3 -m venv venv
source venv/bin/activate

# 2. Instalar as dependências
pip install pytest pytest-playwright
playwright install --with-deps chromium     # pode pedir a senha do sudo

# 3. Rodar os testes (build correto)
pytest teste_sistema.py -v

# 4. Rodar com o navegador visível, em câmera lenta
pytest teste_sistema.py -v --headed --slowmo 700

# 5. Rodar contra o build com defeitos
BUG=1 pytest teste_sistema.py -v --headed --slowmo 700

# 6. Abrir o sistema para o teste manual
xdg-open sistema_matricula.html
```

### Windows (PowerShell)

Instale o Python em [python.org/downloads](https://www.python.org/downloads/) marcando a opção **"Add Python to PATH"**.

```powershell
# 1. Criar e ativar o ambiente virtual
python -m venv venv
venv\Scripts\Activate.ps1

# 2. Instalar as dependências
pip install pytest pytest-playwright
playwright install chromium

# 3. Rodar os testes (build correto)
pytest teste_sistema.py -v

# 4. Rodar com o navegador visível, em câmera lenta
pytest teste_sistema.py -v --headed --slowmo 700

# 5. Rodar contra o build com defeitos
$env:BUG=1
pytest teste_sistema.py -v --headed --slowmo 700
Remove-Item Env:BUG        # voltar ao build correto

# 6. Abrir o sistema para o teste manual
start sistema_matricula.html
```

> Se o PowerShell bloquear a ativação do ambiente virtual com um erro sobre *execution policy*, rode uma vez:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e tente de novo.

### Windows (Prompt de Comando / CMD)

```bat
python -m venv venv
venv\Scripts\activate.bat
pip install pytest pytest-playwright
playwright install chromium

pytest teste_sistema.py -v

set BUG=1
pytest teste_sistema.py -v --headed --slowmo 700
set BUG=

start sistema_matricula.html
```

---

## Resultado esperado

**Build correto** (sem `BUG`):

```
teste_sistema.py::test_st01_login_valido PASSED
teste_sistema.py::test_st02_login_invalido PASSED
teste_sistema.py::test_st03_busca_de_disciplina PASSED
teste_sistema.py::test_st04_busca_sem_resultado PASSED
teste_sistema.py::test_st05_matricula_com_sucesso PASSED
teste_sistema.py::test_st06_disciplina_sem_vagas PASSED
teste_sistema.py::test_st07_matricula_duplicada PASSED
teste_sistema.py::test_st08_fluxo_completo PASSED
8 passed
```

**Build com defeitos** (`BUG=1`): `test_st06_disciplina_sem_vagas` e `test_st07_matricula_duplicada` **falham**, revelando os dois defeitos que o teste de sistema detecta.

Para o teste manual com defeitos, abra o arquivo HTML no navegador e acrescente `?bug=1` no final do endereço, por exemplo:

```
file:///caminho/para/sistema_matricula.html?bug=1
```

---

## Solução de problemas

| Problema | Causa provável | Solução |
|---|---|---|
| `pytest: command not found` | Ambiente virtual não está ativo | Ative o `venv` novamente (veja o passo 1 do seu sistema) |
| `playwright: command not found` | Dependências não instaladas | Ative o `venv` e rode `pip install pytest pytest-playwright` |
| `pip: command not found` (Mac/Linux) | Comando se chama `pip3` fora do venv | Use `pip3` ou ative o `venv` antes |
| `Executable doesn't exist` ao rodar os testes | Navegador do Playwright não foi baixado | Rode `playwright install chromium` |
| Erro de bibliotecas faltando no Linux | Dependências do sistema ausentes | Rode `playwright install --with-deps chromium` |
| `BUG=1` não tem efeito no Windows | Sintaxe de variável é diferente | Use `$env:BUG=1` (PowerShell) ou `set BUG=1` (CMD) |
| Testes de defeito passando quando deveriam falhar | A variável `BUG` não está definida na mesma janela do terminal | Defina a variável e rode o `pytest` no mesmo terminal |

---

## Conceitos demonstrados

- **Teste de sistema**: avalia o sistema completo, ponta a ponta, contra os requisitos, com visão de caixa-preta.
- **Teste manual**: execução de casos de teste por uma pessoa, com registro do resultado obtido.
- **Automação**: o mesmo cenário repetido por script, ideal para **regressão** (rodar a cada mudança).
- **Smoke test**: `ST-01` e `ST-05` podem servir como verificação rápida de que o build está de pé.

## Referências

- SOMMERVILLE, Ian. *Engenharia de software*. 10. ed. São Paulo: Pearson, 2018.
- ISTQB. *Certified Tester Foundation Level (CTFL) Syllabus*. Versão 4.0. 2023.
- [Documentação do Playwright para Python](https://playwright.dev/python/)
- [Documentação do pytest](https://docs.pytest.org/)