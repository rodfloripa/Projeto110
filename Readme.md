

# Template IA - Production Ready

Template base estruturado para projetos de Inteligência Artificial e pipelines de processamento de documentos, com geração de embeddings, configuração centralizada, validação de dados e logging padronizado. A arquitetura foi organizada para facilitar a manutenção, a escalabilidade e a integração com diferentes ambientes de execução, incluindo ambientes locais, Databricks e AWS.

## 1. O que o projeto faz

<p align="justify">1. <strong>Configuração centralizada (<code>config/settings.py</code>):</strong> valida parâmetros utilizando Pydantic (<code>Settings</code>), carregando variáveis localmente por meio de arquivos <code>.env</code> ou por variáveis de ambiente e secrets em ambientes de nuvem, como Databricks e AWS. Essa abordagem evita a utilização dispersa de <code>os.getenv()</code> pelo código e centraliza o gerenciamento das configurações.</p>

<p align="justify">2. <strong>Carga e validação de dados (<code>src/data_loader.py</code>):</strong> realiza a leitura de documentos tabulares armazenados em <code>data/documents.csv</code>, verifica a existência da coluna obrigatória <code>text</code> e remove registros vazios antes de encaminhar os dados para as próximas etapas do pipeline.</p>

<p align="justify">3. <strong>Geração de embeddings (<code>src/embeddings.py</code>):</strong> transforma textos em representações vetoriais numéricas de 1536 dimensões. Suporta execução local determinística por meio de um modo simulado (<code>USE_MOCK_EMBEDDINGS=true</code>), sem acessar a API da OpenAI, ou integração direta com o serviço de embeddings da OpenAI.</p>

<p align="justify">4. <strong>Orquestração do pipeline (<code>src/pipeline.py</code> e <code>src/main.py</code>):</strong> coordena a execução completa do fluxo, incluindo leitura dos documentos, geração dos embeddings e verificação das dimensões dos vetores produzidos. A execução utiliza logs estruturados, centralizados em <code>src/logger.py</code>.</p>

## 2. Estrutura do projeto

```text
portfolio-template-ia/
├── config/
│   └── settings.py        # Configurações e validação com Pydantic
├── data/
│   └── documents.csv      # Base de exemplo para entrada do pipeline
├── src/
│   ├── data_loader.py     # Leitura e validação dos dados
│   ├── embeddings.py      # Geração de embeddings (modo mock ou OpenAI)
│   ├── logger.py          # Configuração de logs estruturados
│   ├── main.py            # Ponto de entrada da aplicação
│   └── pipeline.py        # Orquestração do fluxo
├── tests/
│   └── test_settings.py   # Testes automatizados com pytest
├── .env.example           # Modelo de variáveis de ambiente
├── Makefile               # Atalhos de configuração, execução e testes
└── requirements.txt       # Dependências do projeto
```

## 3. Pré-requisitos

<p align="justify">Para executar o projeto, é necessário possuir Git, Python 3.12 ou superior, além das ferramentas <code>make</code> e <code>pip</code>. A utilização do Python 3.12 é recomendada para manter a compatibilidade binária com bibliotecas científicas como <code>pandas</code> e <code>numpy</code>.</p>

## 4. Instalação e configuração

### 4.1. Clonar o repositório

```bash
git clone https://github.com/rodfloripa/portfolio-template-ia.git
cd portfolio-template-ia
```

### 4.2. Criar e ativar o ambiente virtual

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 4.3. Instalar as dependências

<p align="justify">Execute o comando abaixo para preparar o ambiente e instalar as dependências definidas no projeto por meio do <code>Makefile</code>.</p>

```bash
make setup
```

<p align="justify"><strong>Observação:</strong> caso ocorra algum conflito de versão entre as bibliotecas <code>openai</code> e <code>httpx</code>, atualize o SDK da OpenAI:</p>

```bash
pip install --upgrade "openai>=1.58.0"
```

### 4.4. Configurar as variáveis de ambiente

<p align="justify">Configure o arquivo <code>.env</code>, gerado durante a preparação do ambiente, definindo os parâmetros necessários para a execução. Para executar localmente sem acessar a API da OpenAI e sem consumir créditos, mantenha o modo simulado ativado:</p>

```ini
OPENAI_API_KEY=sk-proj-local-mock
USE_MOCK_EMBEDDINGS=true
MODEL_NAME=gpt-4o
EMBEDDING_MODEL=text-embedding-3-small
TEMPERATURE=0.2
```

<p align="justify"><strong>Importante:</strong> o valor <code>sk-proj-local-mock</code> é apenas um valor fictício para ambientes de simulação. Não representa uma chave válida da OpenAI. Com <code>USE_MOCK_EMBEDDINGS=true</code>, a geração dos vetores utiliza a implementação simulada, sem realizar chamadas externas à API.</p>

## 5. Execução do projeto

### 5.1. Executar o pipeline

<p align="justify">Com o ambiente virtual ativado e as configurações definidas, execute o pipeline completo:</p>

```bash
make run
```

### 5.2. Executar os testes automatizados

<p align="justify">Para verificar o funcionamento das configurações e executar os testes automatizados utilizando <code>pytest</code>, execute:</p>

```bash
make test
```

## 6. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.12+ | Linguagem principal |
| Pydantic | Validação e gerenciamento de configurações |
| Pandas | Leitura e manipulação dos dados tabulares |
| NumPy | Manipulação de vetores numéricos |
| OpenAI SDK | Integração com a API de embeddings |
| Python-dotenv | Carregamento de variáveis de ambiente |
| Pytest | Testes automatizados |
| Logging | Registro padronizado de eventos |
| Makefile | Automação de comandos |

## 7. Considerações arquiteturais

<p align="justify">O projeto adota uma organização modular, separando responsabilidades entre gerenciamento de configurações, carregamento de dados, geração de embeddings, logging e orquestração. Essa separação facilita a manutenção, os testes individuais e a substituição de componentes sem exigir alterações generalizadas na aplicação.</p>

<p align="justify">A utilização do Pydantic permite validar as configurações antes da execução, enquanto o modo simulado de embeddings possibilita desenvolver e testar o pipeline localmente sem depender de serviços externos ou consumir créditos de API.</p>

<p align="justify">A estrutura também estabelece uma base para futuras extensões, como integração com bancos vetoriais, implementação de sistemas RAG (Retrieval-Augmented Generation), processamento de documentos em larga escala e implantação em ambientes de nuvem.</p>

</div>

**Observação:** mantive a estrutura e os comandos informados, sem presumir funcionalidades adicionais no código. Também corrigi o endereço do repositório para URL direta, sem a sintaxe de link Markdown dentro do bloco de código.
