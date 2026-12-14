## Regras compartilhadas (fonte: orionpay-merchant-service)

As regras de dinheiro, do razão e do schema valem para todos os serviços e ficam num lugar só, o repositório
`orionpay-merchant-service`. **Não copie o texto delas para cá: aponte.** Uma cópia envelhece sem ninguém perceber.
Na máquina, os repositórios são irmãos (`../orionpay-merchant-service/`); fora dela, use os links do GitHub.

- **Fluxo que move dinheiro** (autorização, saque, antecipação, liquidação, estorno, saldo, razão): skill
  `orionpay-specialist`, em [GitHub](https://github.com/franciscoaraujo/orionpay-merchant-service/blob/main/.claude/skills/orionpay-specialist/SKILL.md)
  ou `../orionpay-merchant-service/.claude/skills/orionpay-specialist/SKILL.md`.
- **Testes** (criar, corrigir, provar um bug): skill `orionpay-tester`, em
  [GitHub](https://github.com/franciscoaraujo/orionpay-merchant-service/blob/main/.claude/skills/orionpay-tester/SKILL.md)
  ou `../orionpay-merchant-service/.claude/skills/orionpay-tester/SKILL.md`.
- **Decisões de modelo** ([`docs/adr/`](https://github.com/franciscoaraujo/orionpay-merchant-service/tree/main/docs/adr)):
  - 0001: o saldo do lojista é só dinheiro liberado.
  - 0002: dinheiro só sai pelo saque; os saques presos por timeout são do `orionpay-merchant-payout`.
  - 0003: todo journal novo é partida dobrada (contrapartida numa conta da casa).
  - 0004: a parcela só é liberada depois que a bandeira liquida a venda e a conciliação casa.
- **Schema** (`core`, `ops`, `accounting`, `audit`): é do merchant-service, versionado com Flyway em
  `src/main/resources/db/migration`. Mudança nesses schemas é uma migration nova num PR de lá; os outros serviços só leem e gravam neles (schema próprio de um
  serviço, como o `visa_interchange`, fica no repositório dele).
- **Ordem de deploy e backlog transversal** (`DB-*`, `FIN-*`, `SEC-*`): seção "Banco de dados" do
  [`AGENTS.md`](https://github.com/franciscoaraujo/orionpay-merchant-service/blob/main/AGENTS.md) e
  [`docs/BACKLOG.md`](https://github.com/franciscoaraujo/orionpay-merchant-service/blob/main/docs/BACKLOG.md) do merchant-service.
- **Mudou uma regra destas?** O PR é no merchant-service; depois, `python -I tools/agents/sync_regras_compartilhadas.py`
  de lá atualiza este bloco em todos os serviços.
