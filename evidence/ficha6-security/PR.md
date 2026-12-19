# Corrigir dependências vulneráveis Spring Boot e Log4j — Ficha 6, LETI-129360

O POM atual resolve Tomcat 10.1.19 e Spring Framework 6.1.5 através de Spring Boot
3.2.4. O Trivy encontrou 67 registos de vulnerabilidade, incluindo CVEs críticos
no Tomcat e CVE-2026-49844 no Log4j API.

Esta proposta atualiza apenas spring-boot-starter-web 3.2.4 → 3.5.16 e
Log4j 2.25.4 → 2.25.5. Mantém Java 21 e a família Spring Boot 3, sem alterar
código da aplicação nem atualizar indiscriminadamente outras dependências.
O starter fornece a árvore transitiva correspondente à versão corretiva.

Validação em 13/12/2026, Docker Desktop Apple Silicon:

- `mvn -B -ntp clean verify` em maven:3.9-eclipse-temurin-21: 289 testes,
  zero falhas/erros/ignorados; JAR executável gerado.
- JAR executado em eclipse-temurin:21-jre-alpine, porta 127.0.0.1:18081:
  `/register` respondeu REGISTERED e gameId. Contentor removido no final.
- `aquasec/trivy:0.68.2 fs --scanners vuln --format json /workspace/pom.xml`:
  67 registos antes, zero depois. Esta análise do POM não garante ausência
  de vulnerabilidades nem substitui auditoria da imagem ou testes completos.

Os JSON do scanner e logs reais estão nesta pasta. Não foram feitos push,
PR ou merge. Pedir revisão a Ricardo Oliveira (113146) ou Rebeca Noronha
(129763). A proprietária deve ativar os alertas Dependabot e consultar os
avisos oficiais e condições de exploração antes do merge.

Base: 57a771b, independente do ramo de documentação e pipeline.
