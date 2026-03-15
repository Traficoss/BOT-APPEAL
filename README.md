# 🤖 Appeal Bot

Bot de **Discord feito em Python usando discord.py** para gerenciamento de **appeals de punição** no servidor.

# CODIGO NAO COMPLETO PARA PORTFÓLIO

[![Assistir vídeo](https://cdn.discordapp.com/attachments/1482816951465021480/1482823341004947640/unknown_2026.03.15-16.12_clip_1.mp4?ex=69b85a5a&is=69b708da&hm=e1b09b36e3022a0de48fc1c8bbe9cd5e698255f1810955c1c71456c1539cef56&)

## 📋 Funções do Bot

* 📩 Sistema de **envio de appeals** via formulário (`/appeal`)
* ✅ / ❌ **Aceitar ou recusar appeals** com botões interativos
* 👤 DM automática para o usuário com o resultado do appeal
* 🖼️ Mostra **avatar/nickname** do usuário no embed
* 📝 Motivos de recusa personalizáveis: **Falta de provas, Decisão final da staff, Incompleto**
* ⏳ Histórico básico do envio (timestamp na DM e embed)

---

# 📦 Requisitos

Antes de usar o bot, instale:

* Python **3.9 ou superior**
* Biblioteca **discord.py**

Instalar dependência:

```bash
pip install discord.py
```

---

# 🚀 Como usar

## 1️⃣ Baixe ou clone o repositório

```bash
git clone https://github.com/seuusuario/nxm-discord-appeals-bot.git
```

## 2️⃣ Abra o arquivo

```
bot.py
```

## 3️⃣ Configure os dados do seu servidor

No topo do código existem algumas variáveis que **precisam ser alteradas**:

```python
APPEAL_CHANNEL_ID = 123       # ID do canal que receberá os appeals
STAFF_ROLE_ID = 123           # ID do cargo da staff (apenas quem tiver pode aceitar/recusar)
```

> ⚠️ Troque o `123` pelos IDs corretos do seu servidor.

---

# ⚙️ Configuração

## 🔑 TOKEN

No final do código:

```python
bot.run("SEU_TOKEN_AQUI")
```

---

## 🛡️ Cargo de Staff

* Apenas usuários com esse cargo podem **aceitar ou recusar appeals**.
* O embed mostra o **staff responsável** quando aceita ou recusa.

---

## 📋 Canal de Appeals

* Todos os appeals enviados via `/appeal` vão para o **canal configurado em `APPEAL_CHANNEL_ID`**.
* Cada embed mostra:

  * Usuário que enviou
  * Nickname no servidor
  * Motivo da punição
  * Motivo do appeal
  * Clip (se houver)
  * Timestamp de envio

---

# 📋 Sistema de Appeals

Comando:

```
/appeal
```

* Abre um **formulário modal** solicitando:

  * Nickname no servidor
  * Motivo da punição
  * Explicação do motivo do appeal
  * Link de clip (opcional)

Depois de enviado:

* Vai para o **canal de appeals** com embed bonito
* Staff pode **Aceitar ou Recusar** via botões

### ✔ Aceitar

* Embed do canal fica **verde**
* Staff responsável é mostrado
* DM automática enviada para o usuário com **avatar/nickname** e mensagem de sucesso

### ❌ Recusar

* Embed do canal fica **vermelho**
* Staff responsável é mostrado
* Menu de seleção com motivos de recusa:

  * Falta de provas
  * Decisão final da staff
  * Incompleto
* DM automática enviada para o usuário com **avatar/nickname**, motivo e timestamp

---

# ▶️ Rodar o Bot

Execute:

```bash
python bot.py
```

Se tudo estiver correto aparecerá no terminal:

```
Bot ligado como <nome do bot>
```

---

# 🔐 Intents necessários

No painel do bot ative:

* **MESSAGE CONTENT INTENT**
* **SERVER MEMBERS INTENT**

Painel:
[https://discord.com/developers/applications](https://discord.com/developers/applications)

---

# 📁 Estrutura recomendada

```
nxm-discord-appeals-bot
│
├── bot.py
├── README.md
└── requirements.txt
```

**requirements.txt**:

```
discord.py
```
# APPEAL, QUANDO DIGITAR O COMANDO /APPEAL ABRIRA ESSA GUI
![Imagem](https://i.imgur.com/NCJrCZ8.png)

# MENSAGEM QUANDO ENVIADA PARA O CANAL DE APPEAL ( STAFF ) 
![Imagem](https://i.imgur.com/wIihKiv.png)

# APPEAL QUANDO ENVIADO ( DM DA PESSOA QUE ENVIOU )
![Imagem](https://i.imgur.com/MfZgdyu.png)

# APPEAL QUANDO ACEITO ( DM DA PESSOA QUE ENVIOU O APPEAL )
![Imagem](https://i.imgur.com/9vzfZhU.png)

# APPEAL QUANDO A STAFF RECUSA
![Imagem](https://i.imgur.com/xzbqEWh.png)

# GUI QUANDO RECUSADO ( MOTIVOS PORQUE FOI RECUSADO )
![Imagem](https://i.imgur.com/i4NJSl5.png)

# APPEAL RECUSADO DM ( DA PESSOA QUE ENVIOU O APPEAL )
![Imagem](https://i.imgur.com/STcdWpW.png)
