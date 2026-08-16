<div align="center">

# 🛡️ Payload Lab Forge

### Educational / Defensive Security Laboratory for Controlled Payload Generation

*Geração controlada → execução simulada → telemetria → detecção → correlação → risco → MITRE mapping → relatório*

[![tests](https://img.shields.io/badge/tests-passing-brightgreen)]()
[![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue)]()
[![platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)]()
[![license](https://img.shields.io/badge/license-MIT-black)]()

</div>

---

## Índice

- [O que é](#o-que-é)
- [Por que este projeto existe](#por-que-este-projeto-existe)
- [Arquitetura](#arquitetura)
- [Módulos](#módulos)
- [Instalação](#instalação)
- [Uso](#uso)
- [Estrutura de um caso](#estrutura-de-um-caso)
- [Demonstração: detectando uma cadeia de ataque](#demonstração-detectando-uma-cadeia-de-ataque)
- [Testes](#testes)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Roadmap](#roadmap)
- [Referências](#referências)

---

> **Educational / defensive security laboratory for controlled payload generation.**
>
> Payload Lab Forge does **not** generate weaponized exploit payloads, malware, persistence mechanisms, credential theft tooling, or destructive commands. It generates deterministic **lab markers** that behave like payloads for the purpose of detection engineering, parser testing, telemetry validation, and incident-response exercises.

## O que é

Payload Lab Forge (PLF) é um laboratório reproduzível para estudar a relação entre:

**geração controlada → execução simulada → telemetria → detecção → correlação → risco → MITRE mapping → relatório**

O projeto transforma "payload generation" em um problema de engenharia defensiva. Em vez de entregar exploits reais, os geradores produzem artefatos sintéticos com identidade, família, fase, parâmetros e indicadores previsíveis.

## Por que este projeto existe

Laboratórios de segurança normalmente testam apenas a detecção final. Isso deixa uma lacuna: como saber se uma regra realmente detecta a cadeia completa quando o evento muda de formato?

O PLF foi criado para:

- criar casos de teste reproduzíveis;
- exercitar parsers e SIEM pipelines;
- gerar variações controladas de uma mesma técnica;
- testar correlação entre eventos;
- validar alertas sem atacar sistemas reais;
- produzir evidência e relatórios automaticamente;
- servir como base para Detection Engineering e Blue Team Labs.

## Princípio de segurança

Todos os payloads são **simulações inertes**. Um gerador pode produzir uma string com aparência de comando, mas a execução real é bloqueada por design. O runner aceita apenas ações do catálogo seguro e transforma ações perigosas em eventos simulados.

## Arquitetura

```text
             ┌─────────────────────┐
             │ Case Definition YAML│
             └──────────┬──────────┘
                        │
              ┌─────────▼─────────┐
              │ Scenario Compiler  │
              └─────────┬─────────┘
                        │
        ┌───────────────┼────────────────┐
        ▼               ▼                ▼
  Payload Factory   Event Factory   IOC Factory
        │               │                │
        └───────────────┼────────────────┘
                        ▼
                 Simulation Runner
                        │
                ┌───────▼────────┐
                │ Detection Engine│
                └───────┬────────┘
                        ▼
                 Correlation Graph
                        │
                 ┌──────▼───────┐
                 │ Risk Scoring │
                 └──────┬───────┘
                        ▼
             MITRE / Evidence / Report
```

## Módulos

| Módulo | Função |
|---|---|
| `plf.generators` | Gera payloads sintéticos |
| `plf.scenarios` | Compila casos de laboratório |
| `plf.telemetry` | Cria eventos normalizados |
| `plf.detection` | Executa regras defensivas |
| `plf.correlation` | Conecta eventos em uma cadeia |
| `plf.risk` | Calcula score explicável |
| `plf.mitre` | Mapeia técnicas simuladas |
| `plf.integrity` | Hash e manifesto de evidências |
| `plf.reporting` | Gera JSON/HTML/Markdown |
| `plf.cli` | Interface de linha de comando |

## Instalação

Requer Python 3.11+.

```bash
git clone https://github.com/SEU-USUARIO/payload-lab-forge.git
cd payload-lab-forge
python -m venv .venv

# Linux/macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate

pip install -e ".[dev]"
```

## Uso

Listar casos:

```bash
plf cases
```

Compilar e executar um caso:

```bash
plf run cases/chain-demo.yaml --out artifacts/chain-demo
```

Executar somente a geração:

```bash
plf generate cases/chain-demo.yaml --out artifacts/generated.json
```

Executar testes:

```bash
pytest -q
```

Gerar relatório:

```bash
plf report artifacts/chain-demo --format html
```

## Estrutura de um caso

Um caso é um arquivo YAML declarativo:

```yaml
id: CHAIN-001
name: "Synthetic chained intrusion"
seed: 1337

steps:
  - id: discovery
    generator: process_marker
    family: discovery
    params:
      action: "system_inventory"

  - id: staging
    generator: encoded_marker
    family: staging
    params:
      value: "LAB_STAGING_TOKEN"

  - id: execution
    generator: process_marker
    family: execution
    params:
      action: "simulated_execution"

detections:
  - rule: PLF-PROC-001
  - rule: PLF-ENC-001

risk:
  weights:
    discovery: 10
    staging: 20
    execution: 40
```

## Demonstração: detectando uma cadeia de ataque

O exemplo `CHAIN-001` simula uma sequência:

1. descoberta;
2. preparação de conteúdo;
3. execução simulada;
4. geração de IOC;
5. correlação dos eventos;
6. aumento do risco por encadeamento;
7. mapeamento para técnicas ATT&CK;
8. geração de relatório.

Nenhum passo executa comandos do sistema.

Exemplo resumido de saída:

```text
CASE CHAIN-001
Events:       6
Detections:   4
Correlations: 2
Risk score:   82/100
Severity:     HIGH

ATT&CK:
  T1082  System Information Discovery
  T1059  Command and Scripting Interpreter (simulated)
```

## Testes

A suíte cobre:

- determinismo por seed;
- schema dos eventos;
- isolamento do runner;
- geração de IOC;
- integridade SHA-256;
- correlação temporal;
- cálculo de risco;
- regras de detecção;
- casos completos;
- regressão de CLI.

```bash
pytest -q
```

## Estrutura do repositório

```text
payload-lab-forge/
├── cases/
│   ├── chain-demo.yaml
│   └── encoded-variation.yaml
├── docs/
│   ├── DESIGN.md
│   ├── SAFETY.md
│   └── DETECTION_ENGINEERING.md
├── plf/
│   ├── generators/
│   ├── scenarios/
│   ├── telemetry/
│   ├── detection/
│   ├── correlation/
│   ├── risk/
│   ├── mitre/
│   ├── integrity/
│   ├── reporting/
│   ├── cli.py
│   └── models.py
├── tests/
├── .github/workflows/ci.yml
├── pyproject.toml
└── README.md
```

## Roadmap

- [x] Payload markers determinísticos
- [x] Casos declarativos
- [x] Telemetria normalizada
- [x] IOC engine
- [x] Detection engine
- [x] Correlation graph
- [x] Risk scoring
- [x] MITRE mapping
- [x] Evidence manifest
- [x] Relatórios
- [x] CI
- [ ] Sigma exporter
- [ ] OpenTelemetry exporter
- [ ] ATT&CK Navigator layer exporter
- [ ] Web UI local
- [ ] Replay de timelines
- [ ] Mutation engine para variações sintéticas
- [ ] Benchmark de regras

## Referências

- MITRE ATT&CK: https://attack.mitre.org/
- Sigma: https://sigmahq.io/
- Python: https://www.python.org/
- Pytest: https://pytest.org/

## Licença

MIT. Consulte `LICENSE`.

## Aviso

Use este projeto somente em ambientes autorizados. O objetivo é estudar defesa, detecção, telemetria e resposta a incidentes — não explorar sistemas de terceiros.
