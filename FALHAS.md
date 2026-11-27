# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-11-27 | `node -e <js> <arg>`: o script lia `process.argv[2]` (undefined) e o Chromium abria `file://undefined` | ler o último argumento (`argv[argv.length-1]`) | infra |
| 2026-11-27 | Neon (`agy -p`) voltou com resposta vazia ao construir: o modo sem tela negou um comando de terminal sem erro | `--dangerously-skip-permissions --sandbox` só na pasta de cópia do teste + aviso "BLOQUEADO" quando vier `denied_actions` | infra |
