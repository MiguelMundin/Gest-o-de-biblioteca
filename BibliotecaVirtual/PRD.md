# PRD — Sistema Web de Gestão de Biblioteca

**Versão:** 1.0  
**Contexto:** Trabalho de Conclusão de Curso do ensino médio técnico  
**Fonte de verdade:** este documento define o escopo funcional aprovado.

## Histórico de decisões

- O sistema controla livros físicos; “Biblioteca Virtual” foi substituído por um nome mais preciso.
- A primeira versão atende instituições de ensino de forma genérica.
- O catálogo é público e leitores possuem área autenticada.
- Perfis são fixos e não haverá editor de permissões.
- Reserva, renovação, multa, e-mail, PDF, CSV e hospedagem estão fora da versão 1.

## Justificativa e problema

Bibliotecas que usam cadernos ou planilhas têm dificuldade para localizar exemplares, identificar atrasos, preservar históricos e controlar quem pode realizar cada operação. O sistema centraliza essas informações e reduz erros de movimentação.

## Objetivo geral

Desenvolver uma aplicação web simples e segura para cadastrar o acervo físico e controlar sua circulação.

## Objetivos específicos

- Diferenciar obras bibliográficas de cópias físicas.
- Manter leitores e funcionários.
- Registrar empréstimos, devoluções e cancelamentos.
- Impedir operações que violem prazos, limites ou situações cadastrais.
- Permitir consulta pública do catálogo.
- Oferecer área pessoal ao leitor.
- Emitir relatórios administrativos imprimíveis.
- Demonstrar modelagem, back-end, front-end, segurança e testes.

## Público-alvo

Bibliotecas escolares ou universitárias, seus leitores, bibliotecários e administradores.

## Glossário

- **Livro ou título:** obra bibliográfica descrita por título, autores e categoria.
- **Exemplar:** cópia física identificada por código patrimonial.
- **Leitor:** aluno, professor ou outro integrante autorizado a receber exemplares.
- **Bibliotecário:** funcionário que mantém acervo, leitores e circulação.
- **Administrador:** funcionário responsável também por contas e perfis.
- **Empréstimo:** retirada de um único exemplar por um leitor.
- **Atraso:** empréstimo ativo cuja data prevista já passou.
- **Inativação:** impedimento de novas operações sem apagar o histórico.

## Escopo

Catálogo público, autenticação, perfis fixos, cadastros de leitores e funcionários, autores, categorias, livros e exemplares, empréstimos, devoluções, cancelamentos, bloqueios, histórico, relatórios, filtros, paginação e impressão.

## Fora do escopo

Reserva, renovação, multa, notificações, recuperação de senha por e-mail, código de barras, PDF, CSV, API REST, SPA, aplicativo, hospedagem, integrações acadêmicas, cursos, turmas, feriados e permissões personalizadas.

## Perfis

| Recurso | Visitante | Leitor | Bibliotecário | Administrador |
|---|---:|---:|---:|---:|
| Catálogo | Consulta | Consulta | Consulta | Consulta |
| Próprio histórico | Não | Consulta | Não aplicável | Não aplicável |
| Leitores | Não | Próprio cadastro | Mantém | Mantém |
| Acervo | Não | Consulta pública | Mantém | Mantém |
| Circulação | Não | Próprias informações | Mantém | Mantém |
| Relatórios | Não | Não | Consulta | Consulta |
| Funcionários e perfis | Não | Não | Não | Mantém |

## Modelo conceitual

- Usuário 1 — 0..1 Leitor.
- Autor N — N Livro.
- Categoria 1 — N Livro.
- Livro 1 — N Exemplar.
- Leitor 1 — N Empréstimo.
- Exemplar 1 — N Empréstimo históricos e no máximo um ativo.
- Usuário funcionário 1 — N movimentações registradas.

## Cadastros

- Usuário: acesso, nome completo, e-mail, senha segura, situação e grupo.
- Leitor: usuário, matrícula, tipo, telefone, situação e motivo de bloqueio.
- Autor: nome e situação.
- Categoria: nome único e situação.
- Livro: título, autores, categoria, editora, ISBN, ano, edição, resumo e situação.
- Exemplar: livro, código patrimonial, localização, situação e observação.
- Empréstimo: leitor, exemplar, datas, situação, responsáveis e justificativas.

## Regras de negócio

- **RN-001:** cada exemplar possui código patrimonial único.
- **RN-002:** um exemplar pertence a um único livro.
- **RN-003:** um livro pode possuir vários exemplares.
- **RN-004:** somente leitores ativos recebem empréstimos.
- **RN-005:** leitores inativos ou bloqueados manualmente não recebem empréstimos.
- **RN-006:** leitor com atraso não recebe novo empréstimo.
- **RN-007:** leitor pode ter no máximo três empréstimos ativos.
- **RN-008:** somente exemplar disponível de livro ativo pode ser emprestado.
- **RN-009:** cada empréstimo contém um exemplar.
- **RN-010:** vencimento ocorre 14 dias corridos após o empréstimo.
- **RN-011:** atraso é derivado da situação e da data prevista.
- **RN-012:** a circulação controla a situação Emprestado do exemplar.
- **RN-013:** devolução encerra o empréstimo e define exemplar disponível ou indisponível.
- **RN-014:** devolução como indisponível exige observação.
- **RN-015:** somente empréstimo ativo pode ser devolvido.
- **RN-016:** somente empréstimo ativo pode ser cancelado.
- **RN-017:** cancelamento exige motivo e responsável.
- **RN-018:** cancelamento libera o exemplar.
- **RN-019:** movimentações não são excluídas.
- **RN-020:** registros com histórico são inativados.
- **RN-021:** leitor bloqueado pode entrar e consultar sua área.
- **RN-022:** registros inativos permanecem em históricos e relatórios.
- **RN-023:** livro inativo não aparece no catálogo nem recebe empréstimo.
- **RN-024:** autor ou categoria inativo não entra em novo livro, mas permanece nas relações existentes.

## Requisitos funcionais

- **RF-001:** permitir consulta pública do catálogo por título, autor e categoria.
- **RF-002:** exibir exemplares e disponibilidade de cada livro.
- **RF-003:** autenticar usuários por nome de acesso e senha.
- **RF-004:** permitir alteração da própria senha mediante senha atual.
- **RF-005:** permitir ao Administrador manter funcionários e atribuir perfil fixo.
- **RF-006:** permitir ao operador manter leitores.
- **RF-007:** permitir bloquear e desbloquear leitor com registro do motivo.
- **RF-008:** permitir ao operador manter autores e categorias.
- **RF-009:** permitir ao operador manter livros.
- **RF-010:** permitir ao operador manter exemplares.
- **RF-011:** registrar empréstimo após validar RN-004 a RN-010.
- **RF-012:** listar e pesquisar empréstimos.
- **RF-013:** registrar devolução conforme RN-013 a RN-015.
- **RF-014:** cancelar empréstimo conforme RN-016 a RN-018.
- **RF-015:** exibir atraso de forma automática.
- **RF-016:** permitir ao leitor consultar seus empréstimos ativos.
- **RF-017:** permitir ao leitor consultar seu histórico e cadastro.
- **RF-018:** emitir relatório de livros, exemplares, funcionários e leitores.
- **RF-019:** emitir relatório de empréstimos ativos e atrasados.
- **RF-020:** imprimir o resultado filtrado dos relatórios.

## Requisitos não funcionais

- **RNF-001:** usar Python, Django e PostgreSQL.
- **RNF-002:** usar HTML5, CSS3, Bootstrap, JavaScript e jQuery.
- **RNF-003:** renderizar páginas com templates Django.
- **RNF-004:** usar ORM e migrations versionadas.
- **RNF-005:** apresentar interface em português do Brasil.
- **RNF-006:** exibir datas no padrão brasileiro.
- **RNF-007:** funcionar em tela de notebook e celular.
- **RNF-008:** validar toda entrada no servidor.
- **RNF-009:** usar autenticação, hash de senha e CSRF do Django.
- **RNF-010:** verificar autorização no servidor.
- **RNF-011:** não armazenar credenciais no repositório.
- **RNF-012:** usar transações nas operações de circulação.
- **RNF-013:** possuir pesquisa, filtros e paginação.
- **RNF-014:** possuir testes automatizados das regras críticas.
- **RNF-015:** funcionar localmente sem depender de internet.

## Casos de uso

### UC-001 — Autenticar

**Ator:** usuário cadastrado.  
**Fluxo principal:** informa acesso e senha; o sistema valida; direciona ao painel apropriado.  
**Alternativas:** credenciais inválidas mostram erro; conta inativa não entra.  
**Relações:** RF-003, RNF-009, CA-001.

### UC-002 — Consultar catálogo

**Ator:** visitante ou usuário.  
**Fluxo principal:** pesquisa; sistema lista livros ativos; usuário abre detalhes e disponibilidade.  
**Alternativa:** nenhum resultado mostra mensagem vazia.  
**Relações:** RF-001, RF-002, RN-023, CA-002.

### UC-003 — Manter leitor

**Ator:** Bibliotecário ou Administrador.  
**Fluxo principal:** informa dados e senha inicial; sistema cria conta e perfil Leitor.  
**Alternativas:** matrícula repetida ou bloqueio sem motivo são recusados.  
**Relações:** RF-006, RF-007, RN-020, CA-003.

### UC-004 — Manter funcionário

**Ator:** Administrador.  
**Fluxo principal:** informa dados, perfil e senha; sistema cria ou atualiza a conta.  
**Alternativa:** Bibliotecário recebe acesso negado.  
**Relações:** RF-005, CA-004.

### UC-005 — Manter livro

**Ator:** operador.  
**Fluxo principal:** informa título, autores, categoria e dados opcionais; sistema salva.  
**Alternativas:** autor/categoria inativo não entra em novo vínculo; ISBN repetido é recusado.  
**Relações:** RF-008, RF-009, RN-024, CA-005.

### UC-006 — Manter exemplar

**Ator:** operador.  
**Fluxo principal:** escolhe livro, código, localização e situação; sistema salva.  
**Alternativas:** código repetido é recusado; exemplar emprestado não é alterado diretamente.  
**Relações:** RF-010, RN-001, RN-012, CA-006.

### UC-007 — Registrar empréstimo

**Ator:** operador.  
**Fluxo principal:** escolhe leitor e exemplar; sistema valida; cria empréstimo; marca exemplar emprestado.  
**Alternativas:** bloqueio, atraso, limite, livro inativo ou exemplar indisponível impedem a operação.  
**Relações:** RF-011, RN-004 a RN-012, CA-007 a CA-010.

### UC-008 — Registrar devolução

**Ator:** operador.  
**Fluxo principal:** abre empréstimo ativo; escolhe destino do exemplar; confirma.  
**Alternativas:** indisponibilidade sem observação ou empréstimo encerrado é recusado.  
**Relações:** RF-013, RN-013 a RN-015, CA-011.

### UC-009 — Cancelar empréstimo

**Ator:** operador.  
**Fluxo principal:** abre empréstimo ativo, informa motivo e confirma; exemplar é liberado.  
**Alternativas:** motivo vazio ou empréstimo encerrado é recusado.  
**Relações:** RF-014, RN-016 a RN-019, CA-012.

### UC-010 — Consultar área do leitor

**Ator:** Leitor.  
**Fluxo principal:** sistema identifica o leitor da sessão e mostra ativos, atrasos, histórico e cadastro.  
**Alternativa:** tentativa de abrir área administrativa é negada.  
**Relações:** RF-016, RF-017, RN-021, CA-013.

### UC-011 — Consultar relatório

**Ator:** operador.  
**Fluxo principal:** escolhe relatório, aplica filtros e consulta resultados; pode imprimir.  
**Alternativas:** filtros sem resultado mostram tabela vazia; acesso sem perfil é negado.  
**Relações:** RF-018 a RF-020, CA-014, CA-015.

## Critérios de aceitação

- **CA-001:** dado um usuário ativo, login correto inicia sessão; login incorreto não inicia.
- **CA-002:** catálogo público mostra somente livros ativos e a quantidade disponível.
- **CA-003:** leitor salvo recebe conta, grupo Leitor e nome de acesso igual à matrícula.
- **CA-004:** Bibliotecário recebe HTTP 403 ao acessar manutenção de funcionários.
- **CA-005:** livro sem autor ou categoria não é salvo.
- **CA-006:** dois exemplares não podem compartilhar código patrimonial.
- **CA-007:** empréstimo válido cria previsão 14 dias após a data atual.
- **CA-008:** quarto empréstimo ativo do mesmo leitor é recusado.
- **CA-009:** leitor bloqueado, inativo ou atrasado não recebe empréstimo.
- **CA-010:** exemplar emprestado ou indisponível não recebe novo empréstimo.
- **CA-011:** devolução encerra empréstimo, registra responsável e atualiza exemplar.
- **CA-012:** cancelamento registra motivo, data, responsável e preserva o empréstimo.
- **CA-013:** leitor autenticado visualiza somente suas movimentações.
- **CA-014:** os seis relatórios aceitam seus filtros principais.
- **CA-015:** impressão não exibe navegação, formulários nem botões.
- **CA-016:** `manage.py check`, `makemigrations --check` e a suíte de testes terminam sem erro.

## Mensagens importantes

- “O leitor possui empréstimo em atraso.”
- “O leitor já atingiu o limite de três empréstimos ativos.”
- “O exemplar não está disponível para empréstimo.”
- “Informe o motivo do bloqueio.”
- “Informe uma observação para o exemplar indisponível.”
- “Somente empréstimos ativos podem ser devolvidos/cancelados.”

## Premissas, restrições e dependências

- A instituição define códigos patrimoniais e localizações.
- Todos os leitores seguem a mesma política de circulação.
- O servidor local possui Python e PostgreSQL.
- A preparação dos dados é manual.
- A interface usa arquivos locais de Bootstrap e jQuery.
- O projeto deve permanecer simples o bastante para ser explicado pelo aluno.

## Melhorias futuras

Reservas, renovações, multas, notificações, código de barras, PDF, CSV, hospedagem, integração acadêmica, calendário de dias úteis e histórico de manutenção.

## Rastreabilidade resumida

| Recurso | Requisitos | Regras | Caso de uso | Aceite |
|---|---|---|---|---|
| Autenticação | RF-003 a RF-005 | RN-020 a RN-022 | UC-001, UC-004 | CA-001, CA-004 |
| Catálogo | RF-001, RF-002 | RN-001 a RN-003, RN-023 | UC-002 | CA-002 |
| Leitores | RF-006, RF-007 | RN-004 a RN-007, RN-020, RN-021 | UC-003 | CA-003 |
| Acervo | RF-008 a RF-010 | RN-001 a RN-003, RN-008, RN-012, RN-024 | UC-005, UC-006 | CA-005, CA-006 |
| Empréstimo | RF-011, RF-012, RF-015 | RN-004 a RN-012 | UC-007 | CA-007 a CA-010 |
| Devolução | RF-013 | RN-013 a RN-015 | UC-008 | CA-011 |
| Cancelamento | RF-014 | RN-016 a RN-019 | UC-009 | CA-012 |
| Área do leitor | RF-016, RF-017 | RN-011, RN-021, RN-022 | UC-010 | CA-013 |
| Relatórios | RF-018 a RF-020 | RN-011, RN-019, RN-022 | UC-011 | CA-014, CA-015 |
