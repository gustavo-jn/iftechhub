# IFTechHub

Site público da startup e do projeto de extensão desenvolvido para a MIL GRAUS AR-CONDICIONADO.

## Páginas

- `index.html`: apresentação da startup, missão, equipe, serviços e contato.
- `demandantes.html`: demandante, demanda, entrevista em vídeo, sete necessidades, três histórias refinadas e os 12 produtos do Product Backlog.
- `desenvolvimento.html`: etapas, três sprints com tarefas e responsáveis, entregas parciais documentadas, discussões, atas e biblioteca dos dez PDFs.
- `demandantes/cliente-1.html`: redirecionamento do endereço antigo para a entrevista na página de Demandantes.

A Área do Participante foi removida. Toda a documentação é acessível sem login.

## Prévia local

Na raiz do projeto, execute `python -m http.server 8765` e abra `http://localhost:8765`.
O site é estático e não exige compilação. Bootstrap e Font Awesome são carregados por CDN; a entrevista usa o YouTube. O menu responsivo usa `js/site.js`.

Para conferir a estrutura HTML, os links locais, as âncoras e a cobertura dos documentos, execute `python scripts/verificar_site.py`.

## Origem do conteúdo

Os documentos originais permanecem em `documentos/`. Os resumos das páginas não alteram os PDFs.

- Datas das sprints: foram adotadas as atas, com as divergências em relação às planilhas explicitadas na página de Desenvolvimento.
- Histórias: foi mantida a ordem do documento refinado; não foram inventadas classificações de prioridade alta, média ou baixa.
- Sprint 1: a conclusão consta na ata da reunião de 20/10/2026.
- Sprint 2: a revisão de 10/11 registra retrabalho na tarefa 105.03.
- Sprint 3: há planejamento para 10/11 a 10/12/2026, sem registro de encerramento nos documentos fornecidos.
- O backlog original prevê e-commerce; a Sprint 3 descreve vitrine com catálogo e direcionamento para WhatsApp. Essa evolução está indicada nas páginas.

## Publicação e subdomínios

Os arquivos estão preparados para publicação como site estático. Inclua `documentos/`, `img/`, `css/` e `js/` no envio à hospedagem.

O requisito de subdomínios precisa ser configurado no provedor do domínio e na hospedagem; criar páginas HTML não cria registros DNS. O repositório não contém domínio personalizado ou configuração de hospedagem que permita efetuar essa mudança.

Para atender à exigência literal, configure dois subdomínios do domínio real da startup, por exemplo `demandantes.<dominio-da-startup>` e `projeto.<dominio-da-startup>`, habilite HTTPS e configure a hospedagem para servir `demandantes.html` e `desenvolvimento.html` como suas entradas. Preserve as pastas de assets e documentos na raiz de cada publicação e ajuste os links entre as três páginas para os endereços públicos finais. Os nomes entre `<...>` são exemplos, não endereços já configurados.
