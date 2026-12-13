# Ficha 6 — LETI-129360 · Grupo 7

Verificação local em 13/12/2026, macOS Apple Silicon, Docker Desktop 29.6.1.
Ramo: `feat/ficha6-documentation`; base analisada `57a771b` (#44).
O ramo local `master` estava desatualizado; não foi alterado.
Não foram modificados o código Java, os relatórios das fichas anteriores,
os ficheiros locais do IDE nem os ficheiros não versionados de outros trabalhos.

## Checklist de requisitos e evidências

| Requisito | Estado | Implementação ou evidência |
| --- | --- | --- |
| D.1–D.3 publicação existente | Validado no GitHub | [Execução 48577365626](https://github.com/LETI-129763/Battleship2/actions/runs/48577365626), variável `DOCKERHUB_USERNAME=leti129763`, secret `DOCKERHUB_TOKEN` existente |
| D.4 execução individual 129360 | Validado localmente | `dockerhub-container.txt`, `dockerhub-registration.json`, `dockerhub-server.log` |
| D.4 restantes membros | Pendente de cada membro | Repetir comandos no README e guardar evidência individual |
| E apresentação convertida do README | Implementado e validado localmente | `pom.xml`, `src/site/site.xml`, CSS local, `docs/index.html` |
| E Javadoc em apidocs | Implementado e validado localmente | `docs/apidocs/index.html`, `javadoc.log` |
| E relatórios Maven, testes e cobertura | Implementado e validado localmente | `docs/project-reports.html`, `docs/surefire.html`, `docs/jacoco/index.html`, `maven-site.log` |
| E ligações e HTTP | Validado localmente | `scripts/check-site.py`; HTTP 200 na raiz e em `/apidocs/` num servidor temporário localhost |
| E preservar apresentação ao gerar Javadoc | Validado localmente | SHA-256 antes/depois idêntico em `index-sha256.txt` |
| E publicação remota das alterações | Bloqueado até aprovação e configuração | Pages atualmente ativo a partir de `master:/docs`; mudar para GitHub Actions |
| F.1 Dependabot alerts | Desativado remotamente | API devolveu 403: `Dependabot alerts are disabled for this repository.`; ativação requer proprietária |
| F.1 atualização automática de dependências | Configuração preparada | `.github/dependabot.yml`; depende da entrada em `master` |
| F.1 Code Scanning | Configuração preparada, sem análise remota | API devolveu 404 `no analysis found`; `.github/workflows/codeql.yml` |
| F.1 vulnerabilidades e proposta de correção | Analisado, proposta testada separadamente | `dependencies-trivy.json`, `vulnerabilities.tsv`; ramo `fix/ficha6-dependencies` |
| F.2 oito etapas sequenciais | Implementado, validado estaticamente | `.github/workflows/completeWorkflow.yaml`; um job sequencial e deploy dependente de sucesso |
| F.2 dependências, compilação, testes e JAR | Validado localmente | `unit-tests.txt`: 289 testes, zero falhas/erros/ignorados; JAR executável e build Docker |
| F.2 Sonar e Quality Gate real | Implementado, bloqueado por configuração | Scanner Maven 5.9.0.7382 com `sonar.qualitygate.wait=true`; faltam organização/projeto/token reais |
| F.2 imagem Docker e smoke test | Validado localmente em arm64 | `docker-build.log`, `built-image-registration.json`, `built-image-server.log` |
| F.2 publicação multi-arquitetura | Configurada, ainda não executada nesta pipeline | Buildx/QEMU, amd64/arm64; publicação anterior D validada remotamente |
| F.2 YAML e Actions | Validado estaticamente | 18 YAML analisados com PyYAML; actionlint sem erros nos quatro workflows novos/alterados (`actionlint.txt`, vazio indica sucesso) |
| F.2 pipeline remota completa | Pendente | Sem push/PR/merge; nenhuma execução nova foi apresentada como concluída |

## Comandos e resultados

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

A análise `aquasec/trivy:0.68.2 fs --scanners vuln` do POM encontrou 67 registos:
38 em Tomcat 10.1.19, vários em Spring Framework/Boot e um em Log4j API.
É uma análise de dependências declaradas/resolvidas, não uma auditoria da imagem
nem uma demonstração de explorabilidade. A proposta separada atualiza apenas
Spring Boot 3.2.4 → 3.5.16 e Log4j 2.25.4 → 2.25.5; passou nos 289 testes,
no smoke test REST e teve zero registos na repetição do mesmo scanner.
As evidências da proposta e o texto para revisão estão no ramo de segurança.

## Ações manuais necessárias

A conta LETI-129360 tem `push`, mas `admin=false` e `maintain=false`.
A proprietária Rebeca deve:

1. No GitHub, **Settings → Advanced Security** (ou **Code security and analysis**),
   ativar **Dependency graph** e **Dependabot alerts**. Ativar **Dependabot security
   updates** para propostas corretivas automáticas. Confirmar em **Security →
   Dependabot**. O ficheiro dependabot.yml configura version updates, não ativa alertas.
2. Para CodeQL, manter a configuração avançada de `codeql.yml`, sem ativar ao mesmo
   tempo o Default setup. Após aprovação/merge, executar **Actions → Code Scanning -
   Java** e verificar **Security → Code scanning**. Se Actions pedir autorização de
   segurança, permiti-la em Settings → Actions. O workflow requer `security-events: write`.
3. No SonarQube Cloud, autenticar com GitHub, importar o repositório
   `LETI-129763/Battleship2` numa organização associada à conta proprietária.
   Copiar os valores reais de **Organization key** e **Project key** do projeto.
   Configurar `master` como ramo principal; desativar Automatic Analysis para usar CI.
   Criar um token com permissão Execute Analysis em **My Account → Security**.
4. No GitHub **Settings → Secrets and variables → Actions**, adicionar secret
   `SONAR_TOKEN` e variables `SONAR_ORGANIZATION`, `SONAR_PROJECT_KEY` com esses valores.
   Não colocar o token no código, PR ou logs. A única secret encontrada inicialmente
   era `DOCKERHUB_TOKEN`. Não foi possível identificar publicamente um projeto Sonar
   real: não há configuração no repositório nem check Sonar no commit, e as consultas
   candidatas públicas deram 404; isto não prova que não exista um projeto privado.
5. Em **Settings → Pages → Build and deployment → Source**, escolher **GitHub Actions**,
   preservando o domínio atual. Esta alteração é essencial: o modo atual publica
   `master:/docs` independentemente do Quality Gate. Confirmar que o environment
   `github-pages` permite deploy de `master`.
6. Depois dos merges aprovados, executar a pipeline integrada em `master`. Confirmar
   o Quality Gate real, as tags/digests no Docker Hub e o deploy no endereço Pages.
   Se o gate falhar, corrigir os problemas reais; não desativar a verificação.

Os links do site para as alterações só estarão públicos depois de publicação.
Não foram feitas mudanças administrativas remotas.

## Workflows anteriores

`docker-publish.yml` conserva validação em PR/manual, mas deixou de publicar.
O workflow Sonar anterior, com placeholders e sem análise, tornou-se uma análise
manual real com a mesma configuração da pipeline. Os restantes workflows individuais
foram preservados. Os workflows `maven.yml`, `BuildTest.yml`, `myFlow.yml` continuam
com triggers `main` e não publicam no `master`; são evidências históricas.

A execução Checkstyle 129763 [48577364948](https://github.com/LETI-129763/Battleship2/actions/runs/48577364948)
falhou por oito parâmetros `show_shots`/`show_legend` em Game e IGame. Não há
uma dependência entre esse job e a pipeline nova. Uma regra de proteção de ramo
que exija esse check pode impedir o merge; a colega deve rever isso. Não foi
alterado o seu código ou workflow.

Actionlint global também identificou Actions v3 antigas em BuildTest e Qodana e
variáveis shell sem aspas em labels.yml. Estes problemas históricos estão fora
dos quatro workflows alterados, que passaram na validação específica.
