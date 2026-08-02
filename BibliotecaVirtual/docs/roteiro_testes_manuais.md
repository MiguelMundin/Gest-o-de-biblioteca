# Roteiro de testes manuais

Marque cada item antes da apresentação.

## Instalação

- [ ] Instalar dependências a partir do `requirements.txt`.
- [ ] Conectar ao PostgreSQL usando o `.env`.
- [ ] Aplicar todas as migrations.
- [ ] Executar `python manage.py check`.
- [ ] Executar `python manage.py test`.

## Acesso

- [ ] Visitante consulta catálogo, mas não abre cadastros.
- [ ] Leitor consulta somente seus empréstimos.
- [ ] Bibliotecário mantém acervo e circulação.
- [ ] Bibliotecário não mantém funcionários.
- [ ] Administrador mantém funcionários.
- [ ] Usuário inativo não entra.

## Acervo

- [ ] Livro exige autor e categoria.
- [ ] Código patrimonial não se repete.
- [ ] Livro inativo não aparece no catálogo público.
- [ ] Exemplar emprestado não pode ser editado diretamente.
- [ ] Pesquisa por título e autor funciona.

## Circulação

- [ ] Empréstimo calcula 14 dias.
- [ ] Quarto empréstimo é recusado.
- [ ] Leitor bloqueado é recusado.
- [ ] Leitor atrasado é recusado.
- [ ] Exemplar indisponível é recusado.
- [ ] Devolução normal libera o exemplar.
- [ ] Devolução indisponível exige observação.
- [ ] Cancelamento exige motivo e preserva histórico.

## Relatórios e interface

- [ ] Os seis relatórios abrem para operador.
- [ ] Filtros retornam resultados corretos.
- [ ] Impressão remove menus e botões.
- [ ] Datas aparecem em português e no padrão brasileiro.
- [ ] Interface funciona em notebook e celular.
- [ ] Mensagens de sucesso e erro estão claras.
