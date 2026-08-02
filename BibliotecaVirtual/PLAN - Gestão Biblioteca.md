# Plano definitivo — Sistema Web de Gestão de Biblioteca

## 1. Resumo executivo

Desenvolver um sistema web didático para gerenciamento de uma biblioteca escolar ou universitária, com controle de títulos, exemplares físicos, leitores, funcionários, empréstimos, devoluções, atrasos e relatórios.

O projeto será um monólito Django tradicional, com páginas renderizadas por templates, PostgreSQL, Bootstrap, JavaScript e jQuery. A solução priorizará legibilidade e facilidade de apresentação, sem microserviços, SPA, API REST ou abstrações avançadas.

O sistema será executado localmente no computador da apresentação. O catálogo será público, enquanto operações e informações pessoais exigirão autenticação.

## 2. Decisões tomadas

- Nome oficial: **Sistema Web de Gestão de Biblioteca**.
- Aplicável genericamente a escolas e universidades.
- Perfis fixos: Administrador, Bibliotecário e Leitor.
- Catálogo e disponibilidade públicos.
- Leitores terão login, mas não autocadastro.
- Prazo de empréstimo: 14 dias corridos.
- Limite: 3 empréstimos ativos por leitor.
- Um empréstimo representará um único exemplar.
- Atraso bloqueará automaticamente novos empréstimos.
- Leitores também poderão ser bloqueados manualmente, com motivo.
- Não haverá multas, reservas ou renovações na primeira versão.
- Empréstimos incorretos serão cancelados, nunca excluídos.
- Relatórios serão HTML, filtráveis e preparados para impressão.
- Dados fictícios serão cadastrados manualmente.
- A aplicação será apresentada localmente, sem hospedagem obrigatória.
- O código deverá ser simples, didático e compatível com o conhecimento de um estudante do ensino médio técnico.

## 3. Escopo da primeira versão

- Catálogo público com pesquisa e consulta da disponibilidade.
- Autenticação e alteração de senha.
- Cadastro e manutenção de funcionários.
- Cadastro e manutenção de leitores.
- Cadastro de autores e categorias.
- Cadastro de livros/títulos.
- Cadastro de exemplares físicos.
- Ativação e inativação de registros aplicáveis.
- Bloqueio manual de leitores.
- Registro de empréstimo.
- Registro de devolução.
- Cancelamento justificado de empréstimo ativo.
- Identificação automática de atrasos.
- Bloqueio automático de novos empréstimos por atraso.
- Histórico de empréstimos.
- Área autenticada do leitor.
- Relatórios administrativos com filtros e impressão.
- Paginação, pesquisa, validações e mensagens em português.
- Testes das regras críticas.
- Documentação técnica e funcional.

## 4. Fora do escopo

- Reserva de livros.
- Renovação de empréstimos.
- Multas.
- Notificações por e-mail, SMS ou aplicativo.
- Recuperação automática de senha por e-mail.
- Código de barras e impressão de etiquetas.
- Exportação CSV ou PDF.
- API REST.
- SPA ou aplicativo móvel.
- Hospedagem em produção.
- Integração com sistemas acadêmicos.
- Turmas, cursos, departamentos e calendários acadêmicos.
- Prazos diferentes por tipo de leitor.
- Feriados ou contagem em dias úteis.
- Histórico detalhado de manutenção dos exemplares.
- Perfis ou permissões personalizáveis.

## 5. Perfis e matriz de permissões

| Operação | Visitante | Leitor | Bibliotecário | Administrador |
|---|---:|---:|---:|---:|
| Consultar catálogo público | Sim | Sim | Sim | Sim |
| Consultar disponibilidade | Sim | Sim | Sim | Sim |
| Consultar próprios empréstimos | Não | Sim | Não aplicável | Não aplicável |
| Consultar próprio histórico | Não | Sim | Não aplicável | Não aplicável |
| Visualizar próprio cadastro | Não | Sim | Sim | Sim |
| Alterar própria senha | Não | Sim | Sim | Sim |
| Manter leitores | Não | Não | Sim | Sim |
| Bloquear/desbloquear leitores | Não | Não | Sim | Sim |
| Manter autores e categorias | Não | Não | Sim | Sim |
| Manter livros e exemplares | Não | Não | Sim | Sim |
| Registrar empréstimos | Não | Não | Sim | Sim |
| Registrar devoluções | Não | Não | Sim | Sim |
| Cancelar empréstimo ativo | Não | Não | Sim | Sim |
| Consultar histórico geral | Não | Somente o próprio | Sim | Sim |
| Consultar e imprimir relatórios | Não | Não | Sim | Sim |
| Manter funcionários | Não | Não | Não | Sim |
| Atribuir perfil fixo | Não | Não | Não | Sim |

As permissões serão verificadas no servidor. Ocultar menus ou botões será apenas uma medida visual complementar.

## 6. Cadastros e campos

### Usuário de autenticação

Será adotado um modelo de usuário Django simples, criado no início do projeto a partir de `AbstractUser`, contendo:

- Nome de acesso único;
- Nome completo;
- E-mail;
- Senha gerenciada pelo Django;
- Situação ativa/inativa;
- Grupos e permissões nativos do Django.

Os grupos fixos serão Administrador, Bibliotecário e Leitor.

### Leitor

- Usuário de autenticação relacionado;
- Matrícula interna única;
- Tipo: Aluno, Professor ou Outro;
- Telefone opcional;
- Situação: Ativo, Inativo ou Bloqueado;
- Motivo do bloqueio, obrigatório quando bloqueado;
- Datas de criação e atualização.

O e-mail e o nome completo serão obtidos da conta relacionada.

### Funcionário

O funcionário será representado pelo usuário de autenticação pertencente ao grupo Administrador ou Bibliotecário. Não será criado um segundo cadastro com os mesmos dados.

### Autor

- Nome;
- Situação ativo/inativo.

### Categoria

- Nome único;
- Situação ativo/inativo.

### Livro

Representará a obra ou título bibliográfico:

- Título;
- Um ou mais autores;
- Categoria;
- Editora opcional;
- ISBN opcional e único quando informado;
- Ano de publicação opcional;
- Edição opcional;
- Resumo opcional;
- Situação ativo/inativo;
- Datas de criação e atualização.

### Exemplar

Representará uma cópia física:

- Livro relacionado;
- Código patrimonial único;
- Localização física;
- Situação: Disponível, Emprestado ou Indisponível;
- Observação opcional;
- Datas de criação e atualização.

### Empréstimo

- Leitor;
- Exemplar;
- Data do empréstimo;
- Data prevista para devolução;
- Data efetiva da devolução, quando houver;
- Situação: Ativo, Devolvido ou Cancelado;
- Funcionário que registrou o empréstimo;
- Funcionário que registrou a devolução;
- Funcionário que cancelou;
- Data do cancelamento;
- Motivo do cancelamento;
- Observação da devolução, quando necessária.

## 7. Regras de negócio

As regras serão numeradas definitivamente no `PRD.md`. O conjunto mínimo será:

- **RN-001:** cada exemplar deve possuir código patrimonial único.
- **RN-002:** um exemplar pertence a um único livro.
- **RN-003:** um livro pode possuir vários exemplares.
- **RN-004:** somente leitores ativos podem receber empréstimos.
- **RN-005:** leitores inativos ou bloqueados manualmente não podem receber empréstimos.
- **RN-006:** leitores com empréstimo vencido não podem receber novos empréstimos.
- **RN-007:** cada leitor pode possuir no máximo três empréstimos ativos.
- **RN-008:** somente exemplares disponíveis, vinculados a livros ativos, podem ser emprestados.
- **RN-009:** cada empréstimo contém exatamente um exemplar.
- **RN-010:** a data prevista será 14 dias corridos após a data do empréstimo.
- **RN-011:** atraso significa empréstimo ativo cuja data prevista seja anterior à data atual.
- **RN-012:** a situação “Emprestado” do exemplar será controlada pela circulação.
- **RN-013:** uma devolução encerra o empréstimo e deixa o exemplar disponível ou indisponível.
- **RN-014:** marcar o exemplar indisponível durante a devolução exige observação.
- **RN-015:** somente empréstimos ativos podem ser devolvidos.
- **RN-016:** somente empréstimos ativos podem ser cancelados.
- **RN-017:** cancelamento exige motivo e identificação do responsável.
- **RN-018:** o cancelamento devolve o exemplar à situação disponível.
- **RN-019:** movimentações não podem ser excluídas.
- **RN-020:** registros com histórico devem ser inativados em vez de excluídos.
- **RN-021:** leitores bloqueados manualmente continuam podendo entrar em sua área e consultar o histórico.
- **RN-022:** livros e cadastros inativos permanecem visíveis em históricos e relatórios administrativos.
- **RN-023:** livros inativos não aparecem no catálogo público e não recebem novos empréstimos.
- **RN-024:** autores e categorias inativos não podem ser selecionados em novos livros, mas permanecem associados aos livros existentes.

## 8. Entidades e relacionamentos

- Usuário possui zero ou um perfil de Leitor.
- Usuário pertence a um dos grupos funcionais aprovados.
- Livro possui muitos Autores, e Autor pode participar de muitos Livros.
- Categoria possui muitos Livros.
- Livro possui muitos Exemplares.
- Leitor possui muitos Empréstimos.
- Exemplar possui muitos Empréstimos históricos, mas no máximo um ativo.
- Empréstimo referencia os funcionários responsáveis por registrar, devolver ou cancelar a operação.

A regra “um empréstimo ativo por exemplar” será protegida tanto pela validação da aplicação quanto por restrição compatível no banco de dados.

## 9. Arquitetura proposta

Aplicação monolítica Django com:

- Templates renderizados no servidor;
- ORM do Django;
- PostgreSQL;
- URLs organizadas por aplicação;
- Forms do Django para entradas;
- Views simples e consistentes;
- Funções de serviço somente para regras de circulação que envolvam múltiplas alterações;
- Transações de banco nas operações de empréstimo, devolução e cancelamento;
- Bootstrap e arquivos estáticos locais para permitir apresentação sem internet;
- jQuery somente para pequenas interações;
- Testes com `django.test.TestCase`, sem framework adicional.

Dependências principais previstas:

- Python 3.12 ou versão compatível disponível no ambiente;
- Django 5.2 LTS;
- PostgreSQL 16 ou superior;
- Psycopg 3;
- Bootstrap 5.3;
- jQuery 3.7;
- Biblioteca pequena para carregar `.env`, caso necessária.

## 10. Aplicações Django

- **`contas`**
  - Usuário, leitor, autenticação, alteração de senha, funcionários, grupos e controles de acesso.
- **`acervo`**
  - Autor, categoria, livro, exemplar, catálogo público e disponibilidade.
- **`circulacao`**
  - Empréstimo, devolução, cancelamento, histórico, bloqueios automáticos e área do leitor.
- **`relatorios`**
  - Relatórios administrativos, filtros e impressão.

O projeto de configuração poderá ser chamado `config`.

## 11. Estrutura inicial de diretórios

```text
BibliotecaVirtual/
├── manage.py
├── requirements.txt
├── README.md
├── AGENTS.md
├── PRD.md
├── .env.example
├── .gitignore
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── contas/
├── acervo/
├── circulacao/
├── relatorios/
├── templates/
│   ├── base.html
│   ├── components/
│   └── registration/
├── static/
│   ├── css/
│   ├── js/
│   └── vendor/
└── docs/
    ├── roteiro_demonstracao.md
    └── roteiro_testes_manuais.md
```

Cada aplicação conterá apenas os arquivos necessários, normalmente `models.py`, `forms.py`, `views.py`, `urls.py`, `admin.py`, `tests/`, `migrations/` e templates próprios.

## 12. Organização interna

- **Models:** entidades, escolhas, relacionamentos, restrições simples e propriedades derivadas.
- **Forms:** validações de entrada, rótulos em português e widgets Bootstrap.
- **Services:** somente operações transacionais de empréstimo, devolução e cancelamento.
- **Views:** autorização, recebimento da requisição, chamada de forms/services e renderização.
- **URLs:** prefixos claros, como `/acervo/`, `/contas/`, `/circulacao/` e `/relatorios/`.
- **Templates:** um `base.html`, componentes reutilizáveis pequenos e pastas por aplicação.
- **Arquivos estáticos:** Bootstrap e jQuery locais, CSS geral, CSS de impressão e JavaScript pequeno.
- **Testes:** separados por assunto quando o arquivo único ficar grande.
- **Admin do Django:** poderá ajudar durante desenvolvimento, mas não substituirá as telas obrigatórias do sistema.

Não serão criados repositórios genéricos, camadas DTO, APIs internas ou hierarquias avançadas de classes.

## 13. Autenticação e autorização

- Modelo de usuário definido antes da primeira migration.
- Senhas sempre criadas e alteradas pelos métodos do Django.
- Login por nome de acesso.
- Matrícula será usada como nome de acesso inicial do leitor.
- Funcionários terão nome de acesso definido pelo Administrador.
- Grupos fixos criados por migration de dados ou mecanismo versionado equivalente.
- Decorators ou mixins verificarão autenticação e grupo.
- As consultas da área do leitor sempre usarão o leitor da sessão, nunca um identificador livre recebido da URL.
- Contas inativas não poderão autenticar.
- Leitor bloqueado manualmente poderá autenticar, mas não receber empréstimo.
- Alteração de senha exigirá a senha atual.
- Redefinição administrativa de senha será restrita ao Administrador.

## 14. Estratégia de migrations

- Criar o usuário personalizado antes das demais entidades.
- Gerar migrations pequenas por conjunto coerente de models.
- Revisar cada migration antes de aplicá-la.
- Versionar todas as migrations.
- Criar grupos e permissões fixas por migration de dados reproduzível.
- Não editar migrations já aplicadas em ambientes compartilhados.
- Não apagar migrations para corrigir problemas.
- Usar `makemigrations --check` na validação final.
- Aplicar as migrations em banco vazio antes de considerar a estrutura concluída.
- Alterações futuras de campos obrigatórios deverão incluir estratégia de valor inicial ou migração dos dados existentes.

## 15. Estratégia de testes

### Testes de models e forms

- Unicidade de matrícula, categoria, ISBN informado e código patrimonial.
- Motivo obrigatório no bloqueio manual.
- Motivo obrigatório no cancelamento.
- Observação obrigatória para devolução com exemplar indisponível.
- Validação de ano e campos bibliográficos.

### Testes de circulação

- Empréstimo válido.
- Recusa do quarto empréstimo ativo.
- Recusa para leitor inativo.
- Recusa para leitor bloqueado.
- Recusa para leitor em atraso.
- Recusa de exemplar já emprestado ou indisponível.
- Cálculo de 14 dias corridos.
- Devolução normal.
- Devolução com exemplar indisponível.
- Cancelamento e liberação do exemplar.
- Impossibilidade de devolver ou cancelar duas vezes.
- Preservação do histórico.

### Testes de autorização

- Visitante acessa somente catálogo público.
- Leitor acessa apenas seus dados e movimentações.
- Bibliotecário não mantém funcionários.
- Administrador acessa todas as funções.
- Acesso direto por URL também é bloqueado quando não autorizado.

### Testes de interface e relatórios

- Filtros principais.
- Paginação.
- Mensagens de sucesso e erro.
- Impressão sem menus e controles desnecessários.
- Datas exibidas no padrão brasileiro.

## 16. Estratégia de relatórios

Serão criadas seis páginas dedicadas:

1. Livros;
2. Exemplares;
3. Funcionários;
4. Leitores;
5. Empréstimos ativos;
6. Empréstimos em atraso.

Filtros:

- Livros: título, autor, categoria e situação.
- Exemplares: título, código patrimonial, localização e situação.
- Funcionários: nome, perfil e situação.
- Leitores: nome, matrícula, tipo e situação.
- Empréstimos ativos: leitor, livro, exemplar, período de empréstimo, período de vencimento e indicação de atraso.
- Atrasos: leitor, livro, exemplar e intervalo da data prevista.

As consultas normais serão paginadas. A versão para impressão manterá os filtros, removerá navegação e botões e mostrará todos os resultados filtrados dentro de um limite razoável para o TCC.

## 17. Dados de demonstração

O cadastro será manual e documentado. O conjunto recomendado será:

- 1 Administrador;
- 1 Bibliotecário;
- 5 Leitores;
- 4 Autores;
- 3 Categorias;
- 6 Livros;
- 10 a 12 Exemplares;
- Pelo menos 1 exemplar indisponível;
- 2 empréstimos ativos dentro do prazo;
- 1 empréstimo atrasado;
- 1 empréstimo devolvido;
- 1 empréstimo cancelado;
- 1 leitor bloqueado manualmente.

Todos os nomes e contatos serão claramente fictícios. O roteiro indicará a ordem de cadastro e as senhas de demonstração, mas senhas reais não serão armazenadas no repositório.

## 18. Segurança

- CSRF ativo em todos os formulários.
- Validação obrigatória no servidor.
- Senhas armazenadas exclusivamente pelo Django.
- Controle de permissões no servidor.
- `SECRET_KEY`, credenciais do PostgreSQL, `DEBUG` e hosts em variáveis de ambiente.
- `.env` ignorado pelo Git.
- `.env.example` apenas com nomes e exemplos não sensíveis.
- Consultas pelo ORM, sem SQL manual desnecessário.
- Operações críticas via POST.
- Confirmação visual antes de cancelamentos, bloqueios e inativações.
- Transações atômicas em movimentações.
- Proteção contra alteração de registros de outro leitor.
- Mensagens de erro sem exposição de detalhes internos.
- `DEBUG=False` previsto para eventual publicação futura.
- Dependências registradas no `requirements.txt`.

## 19. Estratégia de documentação

- `README.md`: instalação, PostgreSQL, variáveis de ambiente, migrations, criação do primeiro administrador, execução e testes.
- `PRD.md`: fonte principal dos requisitos funcionais.
- `AGENTS.md`: regras para agentes e desenvolvedores.
- Docstrings curtas apenas em serviços e regras que não sejam óbvias.
- Comentários explicando o motivo de regras, sem comentar linhas triviais.
- Roteiro manual de testes.
- Roteiro de demonstração.
- Mensagens de commit pequenas e objetivas.
- Atualização do PRD sempre que uma regra aprovada mudar.

## 20. Conteúdo planejado para `AGENTS.md`

- Identificação do sistema e contexto do TCC.
- Objetivo geral e objetivos específicos.
- Princípio de simplicidade didática.
- Escopo aprovado e fora do escopo.
- Tecnologias obrigatórias e proibidas.
- Estrutura de diretórios.
- Responsabilidade de cada aplicação.
- Organização de models, forms, services, views, URLs, templates e estáticos.
- Convenções Python e Django.
- Nomes de código em português coerente, sem abreviações obscuras.
- Nomes de classes no singular e templates por recurso.
- Regras para migrations.
- Regras de autenticação, autorização, CSRF e validação.
- Proibição de credenciais e dados pessoais reais.
- Orientação sobre comentários e docstrings.
- Comandos para executar testes.
- Checklist de validação antes de concluir uma funcionalidade.
- Orientação para commits pequenos.
- Padrão de commits, por exemplo:
  - `feat: adiciona cadastro de leitores`
  - `fix: impede empréstimo de exemplar indisponível`
  - `test: cobre bloqueio por atraso`
  - `docs: atualiza regras de circulação`
- Obrigação de consultar o `PRD.md`.
- Proibição de ampliar o escopo sem aprovação.
- Critérios antes de encerrar cada etapa: migration aplicada, testes aprovados, permissão conferida, interface revisada e documentação atualizada.

## 21. Conteúdo planejado para `PRD.md`

- Identificação e versão do documento.
- Histórico das decisões de escopo.
- Justificativa e problema.
- Objetivo geral e objetivos específicos.
- Público-alvo.
- Glossário: livro, título, exemplar, leitor, bibliotecário, empréstimo e atraso.
- Escopo e fora do escopo.
- Perfis e matriz de permissões.
- Cadastros e campos.
- Modelo conceitual.
- Regras `RN-001` em diante.
- Requisitos funcionais `RF-001` em diante.
- Requisitos não funcionais `RNF-001` em diante.
- Casos de uso `UC-001` em diante.
- Fluxos principais e alternativos.
- Critérios de aceitação `CA-001` em diante.
- Mensagens e validações importantes.
- Premissas, restrições e dependências.
- Melhorias futuras.
- Matriz resumida de rastreabilidade entre RF, RN, UC e CA.

Casos de uso mínimos:

- Autenticar;
- Consultar catálogo;
- Manter leitor;
- Manter funcionário;
- Manter livro;
- Manter exemplar;
- Registrar empréstimo;
- Registrar devolução;
- Cancelar empréstimo;
- Consultar área do leitor;
- Consultar e imprimir relatório.

## 22–24. Fases, tarefas e critérios de conclusão

### Fase 1 — Documentação e fundação

**Objetivo:** estabelecer requisitos, ambiente e estrutura básica.

**Funcionalidades:** nenhuma regra operacional completa; apenas fundação executável.

**Componentes previstos:** `PRD.md`, `AGENTS.md`, `README.md`, `.env.example`, `.gitignore`, `requirements.txt`, projeto `config`, templates e estáticos básicos.

**Dependências:** Python, PostgreSQL e VS Code disponíveis.

**Tarefas:**

- Criar e revisar a documentação inicial.
- Configurar Django e PostgreSQL.
- Configurar idioma, fuso horário, arquivos estáticos e templates.
- Disponibilizar Bootstrap e jQuery localmente.
- Criar layout-base e páginas de erro básicas.

**Testes esperados:** `manage.py check`, conexão com banco e página inicial simples.

**Critério de aceite:** projeto instala, migra e inicia seguindo apenas o README.

**Resultado demonstrável:** página-base em português funcionando localmente.

### Fase 2 — Contas, autenticação e perfis

**Objetivo:** entregar autenticação e autorização básica.

**Funcionalidades:** login, logout, alteração de senha, usuários, grupos fixos, funcionários e leitores.

**Componentes previstos:** models e forms de `contas`, templates de autenticação, views protegidas, migration de grupos.

**Dependências:** Fase 1.

**Tarefas:**

- Criar modelo de usuário.
- Criar Leitor.
- Criar grupos fixos e permissões.
- Implementar login, logout e alteração de senha.
- Implementar manutenção de funcionários e leitores.
- Implementar ativação, inativação, bloqueio e desbloqueio.
- Aplicar pesquisa e paginação.

**Testes esperados:** validações de contas, bloqueios e acesso por perfil.

**Critério de aceite:** cada perfil acessa apenas as telas autorizadas, inclusive por URL direta.

**Resultado demonstrável:** Administrador cria bibliotecário; Bibliotecário cria leitor; Leitor entra e altera a senha.

### Fase 3 — Acervo e catálogo público

**Objetivo:** controlar títulos e cópias físicas.

**Funcionalidades:** autores, categorias, livros, exemplares, disponibilidade e catálogo.

**Componentes previstos:** models, forms, views, URLs e templates de `acervo`; pesquisa pública.

**Dependências:** Fases 1 e 2.

**Tarefas:**

- Criar entidades e relacionamentos.
- Implementar manutenção de autores e categorias.
- Implementar manutenção de livros e exemplares.
- Controlar códigos únicos e situações.
- Criar catálogo público e página de detalhes.
- Exibir quantidades disponíveis sem expor dados administrativos.

**Testes esperados:** unicidades, relações, inativação e visibilidade pública.

**Critério de aceite:** visitante consulta títulos ativos e visualiza corretamente a disponibilidade.

**Resultado demonstrável:** cadastro de uma obra com vários exemplares e consulta pública.

### Fase 4 — Empréstimos

**Objetivo:** implementar a retirada segura de exemplares.

**Funcionalidades:** registro e consulta de empréstimos ativos.

**Componentes previstos:** model Empréstimo, `circulacao/services.py`, forms, views e templates.

**Dependências:** leitores e exemplares concluídos.

**Tarefas:**

- Criar o model e constraints.
- Calcular vencimento.
- Validar situação do leitor e do exemplar.
- Validar atrasos e limite de três.
- Alterar exemplar para emprestado em transação.
- Registrar funcionário responsável.
- Exibir mensagens claras para cada impedimento.

**Testes esperados:** todos os cenários de concessão e recusa.

**Critério de aceite:** nenhum empréstimo inválido pode ser criado, mesmo por requisição direta.

**Resultado demonstrável:** bibliotecário registra empréstimo e o catálogo atualiza a disponibilidade.

### Fase 5 — Devolução, cancelamento e histórico

**Objetivo:** completar o ciclo de circulação.

**Funcionalidades:** devolução, indisponibilidade após devolução, cancelamento e histórico.

**Componentes previstos:** serviços e forms de devolução/cancelamento, templates de consulta e histórico.

**Dependências:** Fase 4.

**Tarefas:**

- Implementar devolução atômica.
- Permitir destino disponível ou indisponível.
- Exigir observação quando necessário.
- Implementar cancelamento justificado.
- Impedir movimentação repetida.
- Implementar histórico administrativo e pessoal.
- Exibir atrasos calculados.

**Testes esperados:** devoluções, cancelamentos, histórico e liberação de bloqueio automático.

**Critério de aceite:** todas as movimentações preservam responsáveis, datas e consistência do exemplar.

**Resultado demonstrável:** ciclo completo de empréstimo e devolução, incluindo um cancelamento.

### Fase 6 — Área do leitor

**Objetivo:** disponibilizar informações pessoais de forma segura.

**Funcionalidades:** painel, empréstimos atuais, atrasos, histórico e cadastro somente leitura.

**Componentes previstos:** views e templates autenticados em `circulacao` e `contas`.

**Dependências:** Fases 2, 4 e 5.

**Tarefas:**

- Criar painel resumido.
- Exibir empréstimos ativos e vencimentos.
- Destacar atrasos.
- Exibir histórico.
- Exibir situação cadastral e motivo de bloqueio.
- Garantir isolamento dos dados por sessão.

**Testes esperados:** leitor não acessa dados de outro leitor.

**Critério de aceite:** troca de identificador em URL ou requisição não expõe registros alheios.

**Resultado demonstrável:** leitor acompanha seus livros e histórico.

### Fase 7 — Relatórios e impressão

**Objetivo:** atender à consulta administrativa e apoiar a apresentação.

**Funcionalidades:** seis relatórios, filtros e impressão.

**Componentes previstos:** `relatorios/views.py`, forms de filtro, URLs, templates e `print.css`.

**Dependências:** cadastros e circulação concluídos.

**Tarefas:**

- Criar menu de relatórios.
- Implementar filtros e paginação.
- Criar versão de impressão.
- Exibir data/hora de emissão e filtros utilizados.
- Verificar permissões administrativas.

**Testes esperados:** filtros, combinações vazias, paginação e autorização.

**Critério de aceite:** cada relatório mínimo pode ser filtrado e impresso de forma legível.

**Resultado demonstrável:** impressão de pendências e atrasos sem menus ou botões.

### Fase 8 — Qualidade, documentação e preparação da apresentação

**Objetivo:** tornar a entrega reproduzível e confiável.

**Funcionalidades:** revisão geral, dados manuais e roteiros.

**Componentes previstos:** testes finais, README revisado e documentos em `docs/`.

**Dependências:** todas as fases anteriores.

**Tarefas:**

- Executar todos os testes.
- Testar criação de banco vazio.
- Revisar segurança e permissões.
- Revisar responsividade e português.
- Cadastrar os dados fictícios.
- Preparar roteiro de demonstração.
- Preparar roteiro de testes manuais.
- Conferir PRD e rastreabilidade.
- Registrar limitações e melhorias futuras.

**Testes esperados:** suíte completa e roteiro manual.

**Critério de aceite:** instalação reproduzível, testes aprovados e demonstração completa sem depender de internet.

**Resultado demonstrável:** apresentação simulada do início ao fim.

## 25. Riscos e mitigação

| Risco | Mitigação |
|---|---|
| Escopo crescer durante o desenvolvimento | Usar o PRD como fonte principal e registrar novas ideias como evolução futura |
| Código ficar difícil para o aluno explicar | Preferir recursos nativos do Django, funções pequenas e nomes claros |
| Falha do banco no dia da apresentação | Testar instalação antes, manter backup local e documentar restauração |
| Internet indisponível | Armazenar Bootstrap e jQuery localmente |
| Permissão aplicada apenas na interface | Criar testes de acesso direto às URLs |
| Inconsistência entre empréstimo e exemplar | Usar transações e validação no serviço e no banco |
| Dados fictícios insuficientes | Preparar previamente cenários ativo, atrasado, devolvido, cancelado e bloqueado |
| Alteração tardia do modelo de usuário | Definir o modelo personalizado antes da primeira migration |
| Relatórios de impressão ilegíveis | Criar CSS específico e validar em visualização de impressão |
| Complexidade excessiva | Não criar APIs, camadas ou entidades fora do escopo aprovado |
| Perda de histórico por exclusão | Usar inativação e proteger referências existentes |
| Senhas ou credenciais no Git | `.gitignore`, `.env.example` e revisão final do repositório |

## 26. Roteiro de validação final

1. Instalar o projeto a partir do README em ambiente limpo.
2. Criar o banco PostgreSQL.
3. Configurar variáveis de ambiente.
4. Aplicar migrations.
5. Criar o primeiro Administrador.
6. Executar todos os testes.
7. Criar Bibliotecário e Leitor.
8. Cadastrar autores, categorias, livro e exemplares.
9. Consultar o catálogo sem login.
10. Registrar três empréstimos válidos.
11. Confirmar recusa do quarto.
12. Confirmar recusa de exemplar indisponível.
13. Preparar empréstimo vencido e confirmar bloqueio.
14. Registrar devolução normal.
15. Registrar devolução com exemplar indisponível.
16. Cancelar empréstimo ativo com motivo.
17. Confirmar preservação do histórico.
18. Entrar como Leitor e verificar isolamento dos dados.
19. Entrar como Bibliotecário e confirmar bloqueio da manutenção de funcionários.
20. Executar todos os filtros dos relatórios.
21. Abrir a visualização de impressão.
22. Verificar interface em resolução de notebook e celular.
23. Revisar mensagens, ortografia e datas.
24. Confirmar ausência de segredos e dados reais no repositório.
25. Simular integralmente a apresentação.

## 27. Roteiro sugerido para apresentação do TCC

1. Apresentar o problema enfrentado por bibliotecas que usam controles manuais.
2. Explicar o objetivo do sistema e o público-alvo.
3. Mostrar as tecnologias obrigatórias.
4. Explicar a diferença entre livro e exemplar.
5. Apresentar brevemente o modelo de dados.
6. Mostrar o catálogo público.
7. Entrar como Administrador e explicar os perfis.
8. Mostrar a criação de um leitor.
9. Entrar como Bibliotecário.
10. Cadastrar ou consultar um livro com vários exemplares.
11. Registrar um empréstimo.
12. Mostrar a alteração automática da disponibilidade.
13. Demonstrar o limite ou bloqueio por atraso.
14. Registrar uma devolução.
15. Mostrar um cancelamento preservado no histórico.
16. Entrar como Leitor e exibir a área pessoal.
17. Mostrar um relatório filtrado e sua impressão.
18. Explicar segurança, validações e testes.
19. Apresentar limitações assumidas conscientemente.
20. Encerrar com melhorias futuras: renovação, reserva, notificações, exportações e hospedagem.

A demonstração deve priorizar fluxos já preparados. Cadastros longos podem ser mostrados rapidamente, reservando mais tempo às regras de empréstimo, autorização e relatórios.

## 28. Comando para autorizar a implementação

Quando desejar iniciar, fornecer explicitamente:

> **Aprovo o plano definitivo. Inicie a implementação pela Fase 1, respeitando integralmente o escopo aprovado e sem antecipar funcionalidades de fases posteriores.**

Esse comando autorizará apenas o início da Fase 1. Cada fase deverá terminar com seus testes, critério de aceite e resultado demonstrável antes do avanço para a próxima.
