# 🎯 Carreira Perfeita - Teste de Aptidão Profissional

Uma aplicação moderna e intuitiva que ajuda jovens a descobrir o seu potencial de carreira através de um teste de aptidão personalizado com busca automática de empregos reais. Design inspirado em [carreira-perfeita.lovable.app](https://carreira-perfeita.lovable.app/).

## ✨ Funcionalidades

### 🧠 Teste de Aptidão
- **5 perguntas personalizadas** que avaliam diferentes áreas de interesse
- **Sistema de pontuação inteligente** que identifica o perfil ideal
- **Resultados detalhados** com explicações sobre cada área de carreira

### 💼 Busca Real de Empregos
- **Integração com Net-Empregos.com** - busca em tempo real
- **Busca automática** baseada no perfil identificado
- **Resultados reais** com salários, localizações e links diretos

### 🎨 Interface Moderna
- **Design moderno** inspirado em carreira-perfeita.lovable.app
- **Paleta de cores profissional** (#007bff, #28a745, tons neutros)
- **Tipografia Segoe UI** para melhor legibilidade
- **Layout limpo** com flat design
- **Barra de progresso visual** estilizada
- **Navegação intuitiva** entre perguntas
- **Botões com efeitos hover** e cursor pointer

## 🚀 Como Usar

### 1. Instalação
```bash
# Executa o instalador automático
python instalar_career_app.py
```

### 2. Executar a Aplicação
```bash
python career_test_app.py
```

### 3. Fazer o Teste
1. **Lê cada pergunta** cuidadosamente
2. **Seleciona a opção** que mais te identifica
3. **Navega** entre perguntas com os botões
4. **Vê os resultados** do teu perfil

### 4. Explorar Empregos
1. Após veres os resultados, clica em **"Buscar Empregos Disponíveis"**
2. A aplicação **busca automaticamente** empregos reais no Net-Empregos.com
3. **Explora as oportunidades** encontradas
4. **Clica nos links** para ver detalhes completos
5. **Refaz o teste** se quiseres experimentar outras respostas

## 🎯 Perfis de Carreira Identificados

### 💻 Tecnologia/IT
- **Aptidão**: Programação, análise de dados, inovação digital
- **Empregos**: Desenvolvedor, Analista de Dados, Programador Full-Stack

### 🏥 Saúde
- **Aptidão**: Ajudar pessoas, trabalho em equipa, cuidados
- **Empregos**: Enfermeiro, Técnico de Saúde, Cuidador

### 🔧 Engenharia
- **Aptidão**: Resolver problemas, projetos práticos, soluções técnicas
- **Empregos**: Engenheiro Civil, Engenheiro Mecânico, Técnico

### 👔 Gestão
- **Aptidão**: Liderar equipas, tomar decisões, coordenar projetos
- **Empregos**: Gestor de Projetos, Coordenador, Supervisor

### 💰 Finanças
- **Aptidão**: Trabalhar com números, análise financeira, gestão de recursos
- **Empregos**: Contabilista, Analista Financeiro, Técnico de Contabilidade

## 🛠️ Requisitos Técnicos

### Software Necessário
- **Python 3.6+** (recomendado: Python 3.8+)
- **Conexão à internet** (para busca de empregos)

### Dependências Python
- `tkinter` - Interface gráfica (incluído no Python)
- `requests` - Requisições HTTP
- `beautifulsoup4` - Parsing HTML
- `selenium` - Automação web (opcional)

## 🔧 Resolução de Problemas

### Se a aplicação não abrir:
- Certifica-te de que executas: `python career_test_app.py`
- Verifica se todas as dependências estão instaladas
- Executa: `python testar_career_app.py` para diagnosticar problemas

### Se a busca de empregos não funcionar:
- Verifica a tua conexão à internet
- O site pode estar temporariamente indisponível
- Tenta termos de busca mais genéricos
- O site pode ter mudado a estrutura HTML

### Problemas com Dependências
```bash
# Executa o instalador
python instalar_career_app.py

# Ou instala manualmente
pip install requests beautifulsoup4 selenium
```

## 📱 Dicas de Uso

1. **Responde honestamente** às perguntas para resultados mais precisos
2. **Explora os empregos** sugeridos baseados no teu perfil
3. **Refaz o teste** se quiseres experimentar outras respostas
4. **Navega facilmente** entre perguntas com os botões
5. **Usa termos específicos** na busca de empregos para melhores resultados

## 📁 Estrutura do Projeto

```
Talentos/
├── career_test_app.py      # Aplicação principal
├── instalar_career_app.py   # Script de instalação
├── testar_career_app.py     # Script de testes
├── requirements.txt         # Dependências Python
└── README.md               # Este ficheiro
```

## 🎨 Personalização

### Adicionar Novas Perguntas
Edita o ficheiro `career_test_app.py` e adiciona perguntas ao array `self.perguntas`:

```python
{
    "pergunta": "A tua pergunta aqui",
    "opcoes": [
        ("Opção 1", "valor1"),
        ("Opção 2", "valor2"),
        ("Opção 3", "valor3")
    ]
}
```

### Modificar Perfis de Carreira
Ajusta o dicionário `perfis` na função `calcular_resultado()` para incluir novas áreas.

## 🤝 Contribuições

Esta aplicação foi criada para ser simples e educativa. Sentes-te livre para:
- **Adicionar novas perguntas**
- **Melhorar o algoritmo de pontuação**
- **Integrar com mais sites de emprego**
- **Adicionar novos idiomas**

## ⚠️ Notas Importantes

- A busca de empregos requer **conexão à internet**
- O scraping do site pode ser afetado por mudanças na estrutura HTML
- Use a aplicação de forma **respeitosa** e não sobrecarregue o servidor
- Os resultados de emprego são **reais** e atualizados em tempo real

## 📄 Licença

Este projeto é de código aberto e pode ser usado livremente para fins educativos.

---

**🎯 Desfruta do teu teste de aptidão e boa sorte na tua carreira!**

