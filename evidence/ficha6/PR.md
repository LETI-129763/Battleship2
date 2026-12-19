Objetivo: concluir a distribuição, documentação e pipeline integrada da ficha 6 para LETI-129360, grupo 7.

Implementa `completeWorkflow.yaml` em `master`: dependências, compilação, testes,
análise Sonar com espera pelo Quality Gate, build/smoke Docker, publicação
multi-arquitetura e deploy Pages sequenciais. Evita publicação Docker duplicada,
conservando os workflows e evidências anteriores. Adiciona Dependabot e CodeQL.

Converte o README em apresentação responsiva gerada por Maven, organiza Javadoc
em docs/apidocs e disponibiliza relatórios de testes, cobertura e dependências.
Regista o teste D.4 real da imagem leti129763/battleship-game para LETI-129360.

Validação: 289 testes sem falhas, JAR, build Docker, dois smoke tests REST,
site/Javadoc, links locais e HTTP, preservação da página por hash, 18 YAML e
Actionlint específico. Ver evidence/ficha6/README.md e logs para os limites.

Antes da operação remota, a proprietária tem de ativar alertas Dependabot,
configurar Sonar com as chaves reais e SONAR_TOKEN, e mudar Pages para GitHub
Actions. A pipeline completa ainda não foi executada remotamente. Vulnerabilidades
detadas foram tratadas numa proposta separada em fix/ficha6-dependencies.

Revisão por outro membro necessária; não fazer merge sem validar essas configurações.
