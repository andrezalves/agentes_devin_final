# Agentes no Devin

Catálogo interno de agentes do Devin e do kit que ajuda qualquer área a criá-los, sem SQL e sem Git.

> **Mantenha este repositório privado.** Ele guarda informações internas, como conta da AWS e Workgroup. Nunca inclua senhas, tokens, dados de clientes ou bases.

**Comece por aqui:**
- 📘 [Guia de criação de agentes no Devin](plugins/kit-criacao/skills/criar-agente/references/guia_criacao.md): a documentação completa. Quem não é da área técnica lê só a seção 0.
- 💡 [Exemplos por área](plugins/kit-criacao/skills/criar-agente/references/exemplos.md)
- ⚙️ [Valores padrão da empresa](plugins/kit-criacao/skills/criar-agente/references/valores_padrao.md), para o time de dados preencher

## O que há aqui

| Pasta | Conteúdo |
| --- | --- |
| `plugins/kit-criacao/` | Plugin que entrevista a pessoa e conduz a criação do agente |
| `plugins/kit-criacao/skills/criar-agente/references/` | Guia completo, exemplos por área e valores padrão da empresa |
| `plugins/kit-criacao/skills/avaliar-agente/` | Evals: prova com gabarito que dá nota ao agente |
| `docs/como_subir_no_devin.html` | Passo a passo para instalar pelo `.zip`. Baixe e abra no navegador |

## Instalar no Devin a partir deste repositório

Requer a permissão **Manage plugins** e o repositório liberado para o Devin em **Settings → Repositories**.

1. Vá em **Customize → Plugins → Add plugin → From repository**.
2. Escolha este repositório e informe a subpasta `plugins/kit-criacao`.
3. Instale primeiro só para você e teste. Depois, instale no Workspace.
4. Abra uma **sessão nova** e escreva: `Quero criar um agente`.

## Instalar sem Git

Gere o `.zip` a partir de dentro da pasta do plugin e siga o passo a passo de `docs/`:

```bash
cd plugins/kit-criacao
zip -qrD ../../kit-criacao.zip . -x "*.DS_Store"
```

## Antes de liberar para o time

- [ ] Preencher `plugins/kit-criacao/skills/criar-agente/references/valores_padrao.md`.
- [ ] Instalar e testar o MCP do Atlas no Devin.
- [ ] Criar um agente de teste do começo ao fim.

## Adicionar um agente

1. Crie uma branch.
2. Coloque o agente em `plugins/agente-<area>/`, com `.devin-plugin/plugin.json` na raiz da pasta.
3. Inclua `"./plugins/agente-<area>"` em `optionalPlugins`, no arquivo `.devin-plugin/plugin.json` da raiz.
4. Guarde a avaliação em `plugins/agente-<area>/evals/`, sem dados pessoais. O agente precisa estar **APROVADO**.
5. Rode a validação:

   ```bash
   python3 plugins/kit-criacao/skills/criar-agente/scripts/validate.py .
   ```

6. Abra um PR. Uma pessoa de dados revisa as consultas novas.

**O merge na `main` é a publicação:** as sessões novas do Devin passam a usar a versão atualizada. Por isso, proteja a `main` e exija revisão.

A cada mudança, aumente `version` no `plugin.json` do plugin alterado.
