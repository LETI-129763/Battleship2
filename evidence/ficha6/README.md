# Ficha 6 — LETI-129360 · Grupo 7

Estado verificado em **20/12/2026**, após o merge do PR #54 em `master`.
Commit validado: [`aaa1962`](https://github.com/LETI-129763/Battleship2/commit/aaa1962d49a1f09fd2a1419da75bf92b18bcdff2).

A [pipeline integrada 50663051355](https://github.com/LETI-129763/Battleship2/actions/runs/50663051355)
terminou com sucesso: dependências, compilação, testes, Quality Gate real,
construção/teste/publicação Docker e geração/publicação do site. O deploy Pages
terminou às **18:34:51 UTC** (hora de Lisboa nesta data).
As evidências locais de 13/12/2026 são conservadas abaixo como histórico.

## Checklist de requisitos e evidências

| Requisito | Estado em 20/12/2026 | Implementação ou evidência |
| --- | --- | --- |
| A/B instalação Docker, XAMPP e exercício PHP | Não confirmado nesta revisão | As evidências Docker abaixo não demonstram por si só o exercício XAMPP/Tic-Tac-Toe |
| C WordPress individual 129360 | Estrutura publicada; recuperação não testada nesta revisão | [Repositório WordPress](https://github.com/LETI-129360/WordPress): `docker-compose.yml`, `db/backup.sql`, `wp-content/` e `README.md` presentes; confirmar que o backup recupera o CV |
| D.1–D.3 publicação no Docker Hub | Validado remotamente | [Job pipeline aprovado](https://github.com/LETI-129763/Battleship2/actions/runs/50663051355/job/156329898768), imagem pública [leti129763/battleship-game](https://hub.docker.com/r/leti129763/battleship-game) |
| D.4 execução individual 129360 | Validado localmente em 13/12/2026 | [Contentor](dockerhub-container.txt), [resposta da API](dockerhub-registration.json), [logs](dockerhub-server.log) |
| D.4 restantes membros | Evidência por confirmar para 113146 e 129763 | Cada membro deve executar a imagem publicada com Docker Desktop e registar a sua evidência individual |
| E apresentação convertida do README | Publicado | [Site](https://leti-129763.github.io/Battleship2/), `pom.xml`, `src/site/site.xml` e CSS local |
| E Javadoc em apidocs | Publicado | [Javadoc](https://leti-129763.github.io/Battleship2/apidocs/) |
| E relatórios Maven, testes e cobertura | Publicado | [Relatórios](https://leti-129763.github.io/Battleship2/project-reports.html), [testes](https://leti-129763.github.io/Battleship2/surefire.html), [JaCoCo](https://leti-129763.github.io/Battleship2/jacoco/index.html) |
| E ligações e HTTP | Validado | `scripts/check-site.py` aprovado na pipeline; raiz pública respondeu HTTP 200 na verificação de 20/12/2026 |
| E preservar apresentação ao gerar Javadoc | Validado localmente em 13/12/2026 | SHA-256 antes/depois idêntico em [index-sha256.txt](index-sha256.txt) |
| E publicação via GitHub Actions | Validado remotamente | [Job deploy aprovado](https://github.com/LETI-129763/Battleship2/actions/runs/50663051355/job/156332621389), após sucesso do job pipeline |
| F.1 Dependabot alerts e security updates | Ativação por confirmar com a proprietária | Conta consultada sem administração; consulta de ativação devolveu 404 e consulta de alertas abertos devolveu lista vazia. Isto não confirma a ativação dos alertas nem dos security updates |
| F.1 atualização automática de versões | Configurada e com PRs gerados | `.github/dependabot.yml` em `master`; [PRs Dependabot](https://github.com/LETI-129763/Battleship2/pulls?q=is%3Apr+author%3Aapp%2Fdependabot). Version updates não comprovam a ativação dos alertas |
| F.1 Code Scanning | Análise remota aprovada | [Execução 50663051408, tentativa 2](https://github.com/LETI-129763/Battleship2/actions/runs/50663051408/attempts/2); resultados CodeQL enviados com sucesso; consulta de alertas abertos devolveu lista vazia |
| F.1 correção de dependências vulneráveis | Integrada em master | [PR #46](https://github.com/LETI-129763/Battleship2/pull/46): Spring Boot 3.5.16 e Log4j 2.25.5; [evidências antes/depois](../ficha6-security/) |
| F.2 oito etapas sequenciais | Executado de ponta a ponta | `.github/workflows/completeWorkflow.yaml`; push para `master`, ramo principal deste projeto; deploy depende do sucesso da pipeline |
| F.2 dependências, compilação, testes e JAR | Validado remotamente | Job pipeline: 289 testes, zero falhas/erros/ignorados; JAR executável gerado |
| F.2 Sonar e Quality Gate real | Aprovado | [SonarCloud](https://sonarcloud.io/dashboard?id=LETI-129763_Battleship2&branch=master): cobertura no código novo 100% (mínimo 80%); restantes condições aprovadas; `sonar.qualitygate.wait=true` |
| F.2 importação da cobertura JaCoCo | Corrigida e validada remotamente | [PR #54](https://github.com/LETI-129763/Battleship2/pull/54): scanner lê `${project.reporting.outputDirectory}/jacoco/jacoco.xml`, gerado em `docs/jacoco/jacoco.xml` |
| F.2 imagem Docker e smoke test | Validado remotamente | Construção local da imagem e `scripts/smoke-test.sh` aprovados antes da publicação |
| F.2 publicação multi-arquitetura | Validado remotamente | Buildx/QEMU, `linux/amd64` e `linux/arm64`; tags e digest do commit registados abaixo |
| F.2 YAML e Actions | Validação estática histórica e execução remota aprovadas | [actionlint.txt](actionlint.txt), [correção de referências por SHA](action-pins.md) e pipeline integrada aprovada |
| F.2 evidência individual | Identificar contribuição de cada aluno | A ficha avalia a pipeline individualmente; associar os PRs/commits e as execuções à contribuição de cada membro |
| G operação pública e simulação socio-técnica | Bónus; evidências não identificadas nesta revisão | Confirmar alojamento da app, URL, testes entre grupos, dois tickets por aluno no outro grupo e triagem dos tickets recebidos |

## Execução remota de referência — 20/12/2026

- [Pipeline integrada e deploy Pages](https://github.com/LETI-129763/Battleship2/actions/runs/50663051355): sucesso no commit `aaa1962d49a1f09fd2a1419da75bf92b18bcdff2`.
- SonarCloud: relatório JaCoCo importado; Quality Gate aprovado, com 100% de cobertura **no código novo**. Esta percentagem não representa a cobertura global do projeto.
- Docker Hub: publicadas as tags `leti129763/battleship-game:latest` e `leti129763/battleship-game:sha-aaa1962d49a1f09fd2a1419da75bf92b18bcdff2`, para amd64/arm64.
- Digest publicado: `sha256:06aa9f3e9a34d82ab45f2674a6eefa18e61c155e757742dc63456f8fdae78208`.
- Pages: geração Maven/Javadoc, verificação do site, upload e deploy aprovados; [site público](https://leti-129763.github.io/Battleship2/) respondeu HTTP 200.
- Code Scanning: a primeira tentativa falhou no download do plugin JaCoCo com `429 Too Many Requests` do Maven Central. A tentativa 2 passou e enviou os resultados CodeQL. Não foi necessário alterar código para recuperar esta falha.

As configurações Sonar e Docker e a publicação via Pages estão operacionais,
conforme esta execução.
Os PRs [#52](https://github.com/LETI-129763/Battleship2/pull/52),
[#53](https://github.com/LETI-129763/Battleship2/pull/53) e
[#54](https://github.com/LETI-129763/Battleship2/pull/54) corrigiram,
respetivamente, as referências de Actions, os parâmetros Checkstyle e a importação
JaCoCo. Estes pontos deixaram de estar pendentes.

## Pontos ainda por confirmar ou documentar

1. A proprietária deve confirmar em **Settings → Advanced Security** (ou **Code security and analysis**) que **Dependency graph**, **Dependabot alerts** e **Dependabot security updates** estão ativos. A conta LETI-129360 tem `push`, mas `admin=false` e `maintain=false`; a revisão não comprovou estas definições administrativas.
2. Os alunos 113146 e 129763 devem confirmar a execução individual D.4 e disponibilizar a respetiva evidência. Ausência de evidência nesta pasta não prova que não tenham executado a imagem.
3. Cada aluno deve confirmar a entrega individual WordPress, incluindo recuperação do backup e apresentação do CV, e identificar os seus contributos na pipeline. Para LETI-129360 foi verificada apenas a estrutura publicada, sem restaurar o backup nesta revisão.
4. Confirmar as atividades locais A/B, que não foram verificadas nesta revisão.
5. Se o grupo pretender o bónus G, disponibilizar a aplicação executável no SnapDeploy, como indicado no enunciado, ligar o URL no README e no Pages, testar a aplicação de outro grupo, submeter pelo menos dois tickets por aluno nesse repositório e registar a triagem dos tickets recebidos. O site de documentação no Pages não executa o servidor do jogo.

## Histórico local — 13/12/2026

Verificação em macOS Apple Silicon, Docker Desktop 29.6.1, no ramo
`feat/ficha6-documentation`, base `57a771b` (#44). Os logs e digests desta
secção correspondem à validação local dessa data, não à imagem publicada em 20/12.

```bash
docker pull leti129763/battleship-game:latest
docker run -d --name ficha6-129360 -p 127.0.0.1:18080:8080 leti129763/battleship-game:latest
bash scripts/smoke-test.sh http://127.0.0.1:18080 evidence/ficha6/dockerhub-registration.json
docker logs ficha6-129360
docker stop ficha6-129360
docker rm ficha6-129360
```

Digest obtido, também presente nos logs da publicação D:
`sha256:23458a5b86baf32edbcf44acb8062ea50de849c71e19f2c9fb1ed1b668625685`.
A imagem arm64 respondeu `REGISTERED` para LETI-129360. O erro inicial de
ligação durante o arranque foi recuperado pelos retries do smoke test original.
Os contentores temporários foram parados e removidos.

Ferramentas Maven, Java, Trivy, PyYAML e actionlint foram executadas em Docker.
Não foi instalado software no Mac. A sequência Maven executou os testes e
construiu o JAR; as primeiras tentativas de `site` falharam por incompatibilidades
do descritor/skin, corrigidas antes da geração final bem-sucedida.

```bash
docker run --rm -v "$PWD:/workspace" -w /workspace maven:3.9-eclipse-temurin-21 mvn -B clean verify site
docker run --rm -v "$PWD:/workspace" -w /workspace maven:3.9-eclipse-temurin-21 mvn -B javadoc:javadoc
python3 scripts/check-site.py
docker build -t battleship-game:ficha6 .
docker run -d --name ficha6-built -p 127.0.0.1:18080:8080 battleship-game:ficha6
bash scripts/smoke-test.sh http://127.0.0.1:18080 /tmp/registration.json
docker stop ficha6-built
docker rm ficha6-built
```

A análise histórica `aquasec/trivy:0.68.2 fs --scanners vuln` do POM encontrou
67 registos, incluindo Tomcat, Spring e Log4j. A correção Spring Boot
3.2.4 → 3.5.16 e Log4j 2.25.4 → 2.25.5 passou nos 289 testes e no smoke test REST,
e teve zero registos na repetição do mesmo scanner. Foi entretanto integrada
pelo [PR #46](https://github.com/LETI-129763/Battleship2/pull/46).
As evidências estão em [ficha6-security](../ficha6-security/).
Esta análise do POM não constitui uma auditoria da imagem nem garante ausência
de vulnerabilidades futuras.

## Workflows anteriores

`docker-publish.yml` conserva validação em PR/manual, mas deixou de publicar.
O workflow Sonar manual usa a mesma configuração real da pipeline integrada.
Os restantes workflows individuais foram preservados. Os workflows `maven.yml`,
`BuildTest.yml` e `myFlow.yml` continuam com triggers `main` e não publicam no
`master`; são evidências históricas. A pipeline integrada usa `master`, que é o
ramo principal efetivo deste repositório.

Os oito parâmetros `show_shots`/`show_legend` anteriormente reportados pelo
Checkstyle foram corrigidos pelo PR #53. O check de parâmetros passou no commit
remoto de referência. Os diagnósticos históricos de actionlint constam dos
ficheiros de evidência datados; a validação remota atual da pipeline integrada
está ligada nesta checklist.
