# 🤝 Guia de Contribuição

Obrigado pelo interesse em contribuir! Este documento fornece diretrizes para contribuir com este projeto.

## 📋 Código de Conduta

Por favor, leia e cumpra nosso [Código de Conduta](CODE_OF_CONDUCT.md) para manter uma comunidade acolhedora.

## 🚀 Como Começar

### 1. Fork e Clone
```bash
# Fork o repositório
git clone https://github.com/seu-usuario/transportadora-bi-project.git
cd transportadora-bi-project
```

### 2. Crie uma Branch
```bash
git checkout -b feature/sua-contribuicao
```

**Convenção de branches:**
- `feature/` - Novas funcionalidades
- `fix/` - Correções de bugs
- `docs/` - Melhorias em documentação
- `refactor/` - Refatoração de código
- `test/` - Testes

### 3. Faça suas Alterações

#### Para Power BI (PBIP):
- Trabalhe com arquivos TMDL (Text Model Definition Language)
- Mantenha a estrutura de pastas
- Documente novas medidas DAX em comentários

#### Para SQL:
- Um script por arquivo
- Numbere sequencialmente: `XX_descricao.sql`
- Inclua comentários explicativos

#### Para Documentação:
- Use Markdown com formatação consistente
- Inclua exemplos práticos
- Atualize o índice se aplicável

### 4. Teste suas Alterações

```bash
# Para scripts SQL - teste em banco local
# Para Power BI - valide as medidas DAX
# Para documentação - verifique links e formatação
```

### 5. Commit

**Convenção de commits:**
```bash
git commit -m "feat: adiciona nova medida de receita mensal"
git commit -m "fix: corrige cálculo de taxa de entrega"
git commit -m "docs: atualiza guia de setup"
git commit -m "refactor: reorganiza estrutura de tabelas"
```

**Padrão:**
- `feat:` Nova funcionalidade
- `fix:` Correção de bug
- `docs:` Alterações em documentação
- `style:` Formatação (sem mudança de código)
- `refactor:` Reorganização (sem novas funcionalidades)
- `perf:` Melhoria de performance
- `test:` Adição ou alteração de testes
- `chore:` Alterações em dependências/ferramentas

### 6. Push e Pull Request

```bash
git push origin feature/sua-contribuicao
```

**No GitHub:**
1. Crie um Pull Request (PR)
2. Descreva suas mudanças claramente
3. Vincule issues relacionadas com `Closes #123`
4. Aguarde revisão

## 📝 Padrões de Código

### Power BI / DAX

```dax
// ✅ Bom - Nomes descritivos
Receita Mensal = 
SUMX(
    CALENDAR(DAY(TODAY()-30), TODAY()),
    [Receita Diária]
)

// ❌ Evitar - Nomes genéricos
Medida1 = SUM(Dados[Valor])
```

### SQL

```sql
-- ✅ Bom - Comentários e formatação
SELECT 
    dt.data,
    COUNT(*) AS total_entregas,
    AVG(DATEDIFF(MINUTE, dt_saida, dt_chegada)) AS tempo_medio_minutos
FROM dim_calendario dt
JOIN data_pedido dp ON dt.data = CAST(dp.data_pedido AS DATE)
GROUP BY dt.data
ORDER BY dt.data DESC;

-- ❌ Evitar - Sem comentários, formatação ruim
select * from tabela1 join tabela2 on id=id
```

### Documentação Markdown

```markdown
## ✅ Bom
### Subseção com código de exemplo
Use `backticks` para código inline.

\`\`\`sql
SELECT * FROM tabela;
\`\`\`

## ❌ Evitar
### muito texto sem estrutura clara
sem exemplos práticos ou código confuso
```

## 🔍 Processo de Revisão

1. **Automatizada:** Verificação de linting e testes
2. **Humana:** Revisão de código por mantenedor
3. **Feedback:** Comentários e sugestões
4. **Aprovação:** Merge após aprovação
5. **Publicação:** Incluído na próxima release

## 📊 Áreas de Contribuição

### Alto Valor
- ✨ Novas medidas DAX com casos de uso
- 📈 Melhorias de performance
- 🐛 Correções de bugs
- 📚 Documentação completa
- 🧪 Testes de medidas

### Bem-vindo
- 🔧 Melhorias em scripts SQL
- 📝 Atualizações de documentação
- 🎨 Melhorias visuais no dashboard
- 💡 Sugestões e ideias
- 🌐 Traduções

## 🚫 O que Evitar

- Não commiter arquivos `.pbix` (binários), use `.pbip` ao invés
- Não incluir credenciais ou dados sensíveis
- Não alterar a licença sem consenso
- Não quebrar commits relacionados em múltiplos PRs
- Não mergear seu próprio PR sem revisão

## 🆘 Precisa de Ajuda?

- 💬 Abra uma [Discussion](https://github.com/seu-usuario/transportadora-bi-project/discussions)
- 🐛 Reporte bugs em [Issues](https://github.com/seu-usuario/transportadora-bi-project/issues)
- 📧 Entre em contato: romaine.santos@outlook.com

## 📄 Licença

Ao contribuir, você concorda que suas contribuições serão licenciadas sob a mesma licença do projeto.

---

Obrigado por contribuir! 🎉
