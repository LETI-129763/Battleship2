# Correção do Quality Gate — referências de GitHub Actions

Em 19/12/2026, a tentativa 3 da execução 50540063294 enviou a análise
Sonar com sucesso, mas reprovou a condição `new_security_rating` (C; exigido A).
Os 16 alertas abertos no novo código eram da regra `githubactions:S7637`:
Actions de terceiros referenciadas por versões mutáveis (tags ou ramos).

Esta correção fixa essas referências aos commits das mesmas versões, consultados
na API GitHub e, quando necessário, resolvidos até ao objeto Commit.
As versões ficam em comentários para facilitar a revisão. Não altera o código
Java, os triggers, as permissões nem os critérios do Quality Gate.
Os workflows individuais são preservados; apenas as referências apontadas
pela análise de segurança são fixadas.

| Referência anterior | Commit verificado |
| --- | --- |
| `JetBrains/qodana-action@v2025.3` | [`89eb4357efd2b52e639f3216e63edaf33b82622b`](https://github.com/JetBrains/qodana-action/commit/89eb4357efd2b52e639f3216e63edaf33b82622b) |
| `JetBrains/qodana-action@v2026.2` | [`3f177b5256f93f0d147bb2d0c886399d0cf25145`](https://github.com/JetBrains/qodana-action/commit/3f177b5256f93f0d147bb2d0c886399d0cf25145) |
| `dbelyaev/action-checkstyle@v4.5.0` | [`31843784e30f5135d3e1c786b73f915e2e2708f2`](https://github.com/dbelyaev/action-checkstyle/commit/31843784e30f5135d3e1c786b73f915e2e2708f2) |
| `docker/build-push-action@v7` | [`c3c9e263c25d99ce0380d002d59b67737d91b0dc`](https://github.com/docker/build-push-action/commit/c3c9e263c25d99ce0380d002d59b67737d91b0dc) |
| `docker/login-action@v4` | [`8aa5831fb8d48d8f76594c7ddde61ae58019f550`](https://github.com/docker/login-action/commit/8aa5831fb8d48d8f76594c7ddde61ae58019f550) |
| `docker/setup-buildx-action@v4` | [`f87e5991a6d7451dcb8d9637bfbc97413f497069`](https://github.com/docker/setup-buildx-action/commit/f87e5991a6d7451dcb8d9637bfbc97413f497069) |
| `docker/setup-qemu-action@v4` | [`99012661954931238ded8c8b007157a8430204e1`](https://github.com/docker/setup-qemu-action/commit/99012661954931238ded8c8b007157a8430204e1) |
| `skjolber/maven-cache-github-action@v3.1.1` | [`0b98b5b61d850f7546d6b5ad7ddcd49e6694a2d3`](https://github.com/skjolber/maven-cache-github-action/commit/0b98b5b61d850f7546d6b5ad7ddcd49e6694a2d3) |

## Ficheiros alterados

- `.github/workflows/checkstyle-113146.yml`
- `.github/workflows/checkstyle-129360.yaml`
- `.github/workflows/checkstyle-129763.yaml`
- `.github/workflows/completeWorkflow.yaml`
- `.github/workflows/docker-publish.yml`
- `.github/workflows/myFlow.yml`
- `.github/workflows/qodana-smell-113146.yaml`
- `.github/workflows/qodana-smell-129360.yaml`
- `.github/workflows/qodana-smell-129763.yaml`
- `.github/workflows/qodana_code_quality.yml`

## Validação

- Correspondência das oito versões com os commits verificada pela API GitHub.
- Exatamente 16 referências corrigidas.
- YAML e referências de Actions validados em contentores Docker.
- Os 17 workflows foram analisados com PyYAML dentro de Docker; a comparação
  dos documentos confirmou que apenas os 16 valores `uses` foram alterados.
- O actionlint global apresenta os mesmos seis diagnósticos antes e depois
  (Actions v3 históricas e aspas em `labels.yml`); não há novos diagnósticos.
  Resultados completos: `actionlint-before-pins.txt` e `actionlint-after-pins.txt`.
- A confirmação no Sonar e a publicação integrada requerem nova execução
  em `master`, após revisão e merge deste PR.
