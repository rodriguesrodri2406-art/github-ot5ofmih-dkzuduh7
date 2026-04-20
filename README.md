# ⚽ FutGestão - Sistema de Gerenciamento de Peladas

Sistema completo para organização e gestão de peladas de futebol, desenvolvido com React + TypeScript no frontend e Django REST Framework no backend.

## 🚀 Deploy no Vercel

**🌐 Acesse a aplicação:** [https://futgestao.vercel.app](https://futgestao.vercel.app)

## 👥 Equipe de Desenvolvimento

### Frontend
- **Fabíula de Araujo Brandão** - Desenvolvedora Frontend
  - Responsável por: Interface React/TypeScript, experiência do usuário, design responsivo

### Backend
- **Laura Carolina** - Desenvolvedora Backend Lead
  - Responsável por: Arquitetura Django, APIs REST, autenticação JWT

- **Vinícius Abreu Vasconcelos dos Santos** - Desenvolvedor Backend
  - Responsável por: Modelos de dados, lógica de negócios, integração

---

## 📋 Sobre o Projeto

O FutGestão é uma solução moderna e completa para organizadores de peladas que precisam:
- Cadastrar e gerenciar jogadores com níveis de habilidade
- Agendar e organizar partidas
- Controlar listas de presença em tempo real
- Confirmar participação e pagamentos
- Visualizar estatísticas e histórico
- Gerenciar times e campeonatos

### 🎨 Características Principais

✅ **Frontend React** - React 19 + TypeScript + Tailwind CSS
✅ **Backend Django** - Django REST Framework com autenticação JWT
✅ **Design Responsivo** - Interface adaptável para desktop e mobile
✅ **Autenticação Segura** - Sistema de login com JWT
✅ **Deploy Automático** - Configurado para Vercel
✅ **Banco PostgreSQL** - Banco de dados robusto em produção

---

## 🛠️ Tecnologias Utilizadas

### Frontend
| Tecnologia | Versão | Função |
|-----------|--------|--------|
| React | 19.0.0 | Framework JavaScript |
| TypeScript | 5.8.2 | Tipagem estática |
| Tailwind CSS | 4.1.14 | Framework CSS |
| React Router | 7.14.0 | Roteamento |
| Axios | 1.14.0 | Cliente HTTP |
| React Hot Toast | 2.6.0 | Notificações |
| Lucide React | 0.546.0 | Ícones |

### Backend
| Tecnologia | Versão | Função |
|-----------|--------|--------|
| Django | 4.0+ | Framework web |
| Django REST Framework | - | API REST |
| Django CORS Headers | - | Controle de CORS |
| SimpleJWT | - | Autenticação JWT |
| PostgreSQL | - | Banco de dados |
| WhiteNoise | - | Servir arquivos estáticos |

---

## 🚀 Instalação e Execução Local

### Pré-requisitos

- Node.js (versão 18 ou superior)
- Python (versão 3.8 ou superior)
- pip (gerenciador de pacotes Python)

### Passo 1: Clone o projeto

```bash
git clone <url-do-repositorio>
cd futgestao
```

### Passo 2: Configure o Backend (Django)

```bash
# Instale as dependências Python
pip install -r requirements.txt

# Execute as migrações
python manage.py migrate

# Crie um superusuário (opcional)
python manage.py createsuperuser

# Inicie o servidor Django
python manage.py runserver
```

O backend estará rodando em `http://localhost:8000`

### Passo 3: Configure o Frontend (React)

```bash
# Instale as dependências Node.js
npm install

# Inicie o servidor de desenvolvimento
npm run dev
```

O frontend estará rodando em `http://localhost:3000`

### Passo 4: Acesse o sistema

Abra seu navegador e acesse:

```
http://localhost:3000
```

**Pronto!** O sistema está funcionando localmente. 🎉

---

## 📁 Estrutura do Projeto

```
futgestao/
│
├── backend/                 # Configurações Django
│   ├── settings.py         # Configurações principais
│   ├── urls.py             # URLs principais
│   └── wsgi.py             # WSGI para produção
│
├── users/                  # App de usuários
│   ├── models.py           # Modelo de usuário customizado
│   ├── views.py            # Views de autenticação
│   ├── serializers.py      # Serializers DRF
│   └── urls.py             # URLs de autenticação
│
├── futebol/                # App principal
│   ├── models.py           # Modelos (Jogador, Pelada, etc.)
│   ├── views.py            # ViewSets da API
│   ├── serializers.py      # Serializers DRF
│   └── urls.py             # URLs da API
│
├── src/                    # Frontend React
│   ├── components/         # Componentes reutilizáveis
│   ├── pages/              # Páginas da aplicação
│   ├── context/            # Context API (Auth)
│   ├── services/           # Serviços (API)
│   └── lib/                # Utilitários
│
├── api/                    # Configuração Vercel
│   └── index.py            # Handler para Vercel
│
├── vercel.json             # Configuração Vercel
├── requirements.txt        # Dependências Python
├── package.json            # Dependências Node.js
└── README.md               # Este arquivo
```

---

## 🌐 Deploy no Vercel

### Configuração Automática

O projeto está configurado para deploy automático no Vercel:

1. **Frontend**: Build estático com Vite
2. **Backend**: Serverless functions com Django
3. **Banco**: PostgreSQL (Vercel Postgres)

### Variáveis de Ambiente

Configure no Vercel:

```env
# Django
SECRET_KEY=sua-chave-secreta-aqui
DEBUG=False
DATABASE_URL=postgresql://user:pass@host:port/db

# CORS (opcional)
CORS_ALLOWED_ORIGINS=https://seu-dominio.vercel.app
```

### Deploy Manual

```bash
# Instalar Vercel CLI
npm i -g vercel

# Deploy
vercel --prod
```

---

## 🎮 Como Usar o Sistema

### 1️⃣ Primeiro Acesso

1. Acesse a aplicação
2. Clique em **"Cadastre-se"** para criar sua conta
3. Preencha: Nome, Email, Senha
4. Clique em **"Cadastrar"**

### 2️⃣ Gerenciar Jogadores

1. No menu lateral, clique em **"Meus Jogadores"**
2. Clique no botão **"Novo Jogador"**
3. Informe o nome e selecione o nível de estrelas (0.5 a 5.0)
4. Clique em **"Salvar Jogador"**

### 3️⃣ Agendar Pelada

1. No menu lateral, clique em **"Minhas Peladas"**
2. Clique no botão **"Nova Pelada"**
3. Preencha os dados:
   - Título (ex: "Pelada de Sexta")
   - Data e horário
   - Local
   - Jogadores por time
4. Clique em **"Criar Pelada"**

### 4️⃣ Gerenciar Lista de Presença

1. Na tela de **"Minhas Peladas"**, clique em uma pelada
2. Você verá os detalhes e a lista de inscritos
3. Clique em **"Adicionar à Lista"** para incluir participantes
4. Use os botões para:
   - ✅ Confirmar presença
   - ⬆️⬇️ Reordenar lista
   - ❌ Remover da lista

### 5️⃣ Dashboard

O Dashboard mostra:
- Total de jogadores cadastrados
- Jogadores ativos
- Total de peladas
- Nível médio dos jogadores

---

## 🔧 API Endpoints

### Base URL
- **Local**: `http://localhost:8000/api/`
- **Produção**: `https://futgestao.vercel.app/api/`

### Autenticação

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/register` | Cadastrar novo usuário |
| POST | `/token` | Fazer login |
| POST | `/token/refresh` | Renovar token |
| GET | `/me` | Obter dados do usuário |

### Jogadores

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/jogadores/` | Listar jogadores |
| POST | `/jogadores/` | Criar jogador |
| PUT | `/jogadores/{id}/` | Atualizar jogador |
| DELETE | `/jogadores/{id}/` | Desativar jogador |

### Peladas

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/peladas/` | Listar peladas |
| GET | `/peladas/{id}/` | Obter detalhes |
| POST | `/peladas/` | Criar pelada |
| PUT | `/peladas/{id}/` | Atualizar pelada |

### Gestão de Listas

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/peladas/{id}/jogadores/` | Adicionar jogador |
| DELETE | `/peladas/{id}/jogadores/{jogador_id}/` | Remover jogador |
| PUT | `/peladas/{id}/jogadores/reordenar/` | Reordenar lista |
| PUT | `/peladas/{id}/jogadores/confirmar-presenca/` | Confirmar presença |

---

## 🔒 Segurança

### Autenticação JWT
- Todas as rotas protegidas requerem token JWT
- Token é enviado no header `Authorization: Bearer <token>`
- Refresh token para renovação automática

### Senhas
- Validação de força de senha
- Hash seguro com algoritmo Django padrão

### CORS
- Configurado para aceitar requisições do frontend
- Restrito em produção para domínios específicos

---

## 🐛 Troubleshooting

### Erro de CORS

```bash
# Verifique se o CORS está configurado corretamente
# Em settings.py, adicione seu domínio em CORS_ALLOWED_ORIGINS
```

### Erro de Migração

```bash
# Execute as migrações
python manage.py makemigrations
python manage.py migrate
```

### Erro de Build no Vercel

```bash
# Verifique se todas as dependências estão no requirements.txt
# Verifique se o vercel.json está configurado corretamente
```

### Frontend não conecta com API

```bash
# Verifique se a URL da API está correta em src/services/api.ts
# Em desenvolvimento: http://localhost:8000/api/
# Em produção: https://seu-dominio.vercel.app/api/
```

---

## 📦 Build para Produção

### Frontend

```bash
# Build otimizado
npm run build

# Preview local
npm run preview
```

### Backend

```bash
# Coletar arquivos estáticos
python manage.py collectstatic

# Verificar configurações
python manage.py check --deploy
```

---

## 🔄 Próximas Funcionalidades

- [ ] Sistema de notificações push
- [ ] Geração automática de times balanceados
- [ ] Integração com pagamento (PIX/Cartão)
- [ ] Chat em tempo real
- [ ] Estatísticas avançadas por jogador
- [ ] Modo escuro
- [ ] PWA (Progressive Web App)
- [ ] Exportação de relatórios
- [ ] Sistema de ranking

---

## 📄 Licença

Este projeto é de uso educacional e pode ser modificado e distribuído livremente.

---

## 📞 Suporte

Para dúvidas ou problemas:

1. Verifique a seção de Troubleshooting acima
2. Revise os logs do Vercel
3. Inspecione o console do navegador (F12)
4. Entre em contato com a equipe de desenvolvimento

---

## 🎓 Aprendizados do Projeto

Este projeto demonstra:

- ✅ Arquitetura moderna React + Django
- ✅ API RESTful com Django REST Framework
- ✅ Autenticação JWT segura
- ✅ Deploy serverless no Vercel
- ✅ Design responsivo com Tailwind CSS
- ✅ TypeScript para type safety
- ✅ Boas práticas de organização de código
- ✅ Integração frontend-backend
- ✅ Configuração de produção

---

**Desenvolvido com ❤️ pela Equipe FutGestão**

*Versão 2.0.0 - Abril 2026*

---

## 🔗 Links Úteis

- [Documentação Django](https://docs.djangoproject.com/)
- [Documentação React](https://react.dev/)
- [Documentação Vercel](https://vercel.com/docs)
- [Tailwind CSS](https://tailwindcss.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)