# We Love Katamari REROLL+ Royal Reverie — Tradução PT-BR

Tradução para português do Brasil do jogo **We Love Katamari REROLL+ Royal Reverie** (Bandai Namco, Steam).

> Tradução de fãs, sem fins lucrativos e sem vínculo com a Bandai Namco, **feita por IA (Claude Code, da Anthropic) com revisão do criador**. Você precisa ter o jogo original na Steam; o instalador **não contém nem distribui nenhum arquivo do jogo**, ele altera a sua cópia local.

## O que está traduzido

- As falas do Rei do Cosmos em cada fase, nos resultados e nos finais.
- Os pedidos dos fãs e o que eles dizem depois de cada fase.
- O nome e a descrição de cada objeto que dá para enrolar.
- Menus, guia, telas de carregamento e as variantes de texto por plataforma.
- Texturas, vídeos e imagens com texto desenhado continuam como no original.

## Instalação (Windows)

1. Baixe o `WeLoveKatamari-PTBR-vX.Y.Z.zip` na aba **Releases** e extraia.
2. Feche o jogo.
3. Execute `Instalar-WeLoveKatamari-PTBR.exe` e escolha **1 — Instalar**. Leva cerca de 1 a 2 minutos.
4. Abra o jogo pela Steam e, nas opções, escolha o idioma **English** (a tradução fica no lugar do inglês).

O instalador encontra o jogo sozinho (biblioteca Steam); se não achar, ele pede a pasta que contém `WLKRR.exe`.

**Desinstalar:** rode o instalador de novo e escolha **2 — Restaurar**, ou use *Propriedades > Arquivos instalados > Verificar integridade* na Steam.

**Depois de uma atualização do jogo:** rode o instalador de novo. Ele percebe que a Steam trocou o arquivo e refaz o backup. Textos novos que a tradução ainda não tem aparecem em inglês.

### Aviso do Windows / antivírus

O `.exe` não é assinado digitalmente. O Windows SmartScreen pode mostrar "O Windows protegeu o computador": clique em **Mais informações > Executar assim mesmo**. Alguns antivírus marcam programas empacotados com PyInstaller por engano. Se preferir, use o código-fonte abaixo, que faz exatamente a mesma coisa.

## Rodando pelo código-fonte

Requer Python 3.11+ no Windows.

```bash
pip install -r requirements.txt
python instalar.py                 # menu interativo
python instalar.py instalar --jogo "C:\Program Files (x86)\Steam\steamapps\common\WLKRR"
python instalar.py restaurar
```

Para gerar o `.exe`: `compilar.bat`.

## Como funciona

Os textos do jogo ficam em tabelas (`TextMessageTable`, `TextCommonTable`, `LoadMessage`) dentro do bundle `scriptableobject_assets_all_*.bundle`, com um espaço para cada idioma. O instalador lê cada frase em inglês da sua cópia, procura a tradução em `dados/traducao.json` e grava o português no espaço do inglês.

O texto original do jogo **não é distribuído**: cada linha de `dados/traducao.json` usa o hash FNV-1a 64 da frase em inglês (UTF-16LE) como chave. O original fica em `_backup_ptbr`, dentro da pasta do jogo.

## Problemas conhecidos

- Textos desenhados dentro de imagens e vídeos continuam em inglês.
- Feita na versão 1.25.4 da Steam. Atualizações do jogo podem trazer textos novos, que aparecem em inglês.

## Créditos

- Criador: [kaua0f0m](https://kaua0f0m.github.io/we-love-katamari.html)
- Tradução: Claude Code (Anthropic), seguindo o glossário da tradução do Katamari Damacy REROLL, com revisão do criador
- Jogo original: Bandai Namco

Código do instalador: licença MIT (`LICENSE`). Textos traduzidos: CC BY-NC 4.0 (`LICENSE-TRADUCAO.txt`).
