# Orientações para agentes — Sistema Web de Gestão de Biblioteca

## Contexto e objetivo

Este repositório contém um TCC de ensino médio técnico. O sistema gerencia livros físicos, exemplares, leitores, funcionários, empréstimos, devoluções e relatórios. O código deve ser correto, mas principalmente simples de ler, estudar e apresentar.

O `PRD.md` é a fonte principal dos requisitos. Não transforme sugestões futuras em funcionalidades sem aprovação explícita.

## Tecnologias obrigatórias

- Python, Django e PostgreSQL;
- Templates Django, HTML5 e CSS3;
- Bootstrap, JavaScript e jQuery;
- VS Code como ambiente recomendado.

Não introduza React, Vue, Angular, Tailwind, SPA, API REST, microserviços, filas, containers ou camadas arquiteturais sem necessidade aprovada.

## Aplicações

- `contas`: usuário, leitor, autenticação, funcionários e perfis;
- `acervo`: autor, categoria, livro, exemplar e catálogo público;
- `circulacao`: empréstimo, devolução, cancelamento e área do leitor;
- `relatorios`: relatórios administrativos e impressão;
- `config`: configurações e URLs principais.

## Organização do código

- Models guardam entidades, relações, restrições e propriedades simples.
- Forms validam toda entrada de tela e recebem classes Bootstrap.
- Views verificam permissão, processam forms e renderizam templates.
- `circulacao/services.py` concentra somente operações transacionais.
- URLs devem ter nomes claros e `app_name`.
- Templates reutilizam `templates/base.html` e componentes pequenos.
- Arquivos estáticos próprios ficam em `static/css` e `static/js`; dependências locais ficam em `static/vendor`.

Não crie repositories, DTOs, factories ou classes-base genéricas quando uma função ou ModelForm simples resolver.

## Convenções

- Use português nos nomes de domínio, mensagens e labels.
- Use `snake_case` para funções e variáveis e `PascalCase` para classes.
- Prefira nomes completos; evite abreviações obscuras.
- Use quatro espaços e siga PEP 8.
- Mantenha funções pequenas e com uma responsabilidade.
- Escreva comentários sobre motivos e regras, não sobre instruções óbvias.
- Use docstrings curtas somente onde a intenção não ficar clara pelo nome.

## Templates

- Um diretório por aplicação.
- Formulários usam POST e `{% csrf_token %}`.
- Botões ocultos não substituem autorização na view.
- Listagens administrativas devem ter pesquisa e paginação.
- Datas devem aparecer como `d/m/Y`.
- Mensagens devem informar sucesso ou explicar o impedimento em linguagem simples.

## Migrations

- Gere uma migration para cada mudança coerente de model.
- Revise migrations antes de aplicar.
- Nunca apague ou altere uma migration já compartilhada.
- Não use `--fake` para esconder problemas.
- Execute `python manage.py makemigrations --check` antes de concluir.

## Segurança

- Use o modelo de autenticação e os hashers do Django.
- Nunca grave ou compare senha manualmente.
- Valide entradas no servidor.
- Proteja todos os formulários com CSRF.
- Aplique os perfis no servidor usando `contas/permissoes.py`.
- Operações de circulação devem permanecer atômicas.
- Nunca aceite pela URL um leitor diferente do leitor autenticado na área pessoal.
- Não registre credenciais, `.env` ou dados pessoais reais.

## Testes

Execute:

```powershell
python manage.py check
python manage.py makemigrations --check
python manage.py test
```

Uma funcionalidade só está concluída quando:

- a regra correspondente no PRD foi atendida;
- migrations foram geradas e aplicadas;
- casos válidos e inválidos foram testados;
- acesso direto por URL foi verificado;
- mensagens e interface em português foram revisadas;
- documentação afetada foi atualizada;
- não há credencial ou dado real no diff.

## Commits

Faça commits pequenos e objetivos. Formatos recomendados:

- `feat: adiciona cadastro de leitores`
- `fix: impede empréstimo de exemplar indisponível`
- `test: cobre bloqueio por atraso`
- `docs: atualiza regras de circulação`

Não misture refatoração ampla, nova funcionalidade e documentação não relacionada no mesmo commit.
