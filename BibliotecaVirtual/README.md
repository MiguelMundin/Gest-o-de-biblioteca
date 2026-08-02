# Sistema Web de Gestão de Biblioteca

Projeto de TCC de ensino médio técnico para controlar o acervo físico, leitores, funcionários, empréstimos, devoluções e relatórios de uma biblioteca.

## Tecnologias

- Python 3.12
- Django 5.2 LTS
- PostgreSQL
- HTML5, CSS3, Bootstrap 5.3
- JavaScript e jQuery 3.7

## Preparação do ambiente

1. Instale Python e PostgreSQL.
2. Crie o banco e o usuário definidos no arquivo `.env`.
3. Na pasta do projeto, crie um ambiente virtual:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

4. Copie `.env.example` para `.env` e preencha os dados locais. Nunca envie o `.env` ao repositório.
5. Aplique as migrations:

```powershell
python manage.py migrate
```

6. Crie o primeiro administrador:

```powershell
python manage.py createsuperuser
```

Após criar o superusuário, informe também o campo `nome_completo` quando solicitado. O superusuário possui acesso administrativo completo.

7. Inicie o sistema:

```powershell
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/`.

## Configuração local usada no desenvolvimento

- Host: `localhost`
- Banco: `biblioteca`
- Usuário: `supervisor`
- Porta: `5432`
- Senha: vazia no ambiente local informado

Esses valores são apenas conveniências locais. Em outra máquina, use credenciais próprias no `.env`.

## Testes e verificações

```powershell
python manage.py check
python manage.py makemigrations --check
python manage.py test
```

Os testes criam e removem automaticamente um banco PostgreSQL chamado `test_biblioteca`.

## Ordem recomendada para o cadastro manual

1. Primeiro Administrador;
2. Bibliotecário;
3. Autores e categorias;
4. Livros e exemplares;
5. Leitores;
6. Empréstimos e devoluções.

Consulte `docs/roteiro_demonstracao.md` para preparar os dados fictícios.

## Documentação

- `PRD.md`: requisitos e regras funcionais;
- `AGENTS.md`: convenções para desenvolvimento;
- `docs/roteiro_testes_manuais.md`: validação pela interface;
- `docs/roteiro_demonstracao.md`: preparação e apresentação do TCC.
