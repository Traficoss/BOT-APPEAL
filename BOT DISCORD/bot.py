import discord
from discord.ext import commands
import datetime

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ==============================
# CONFIGURAÇÕES
# ==============================
APPEAL_CHANNEL_ID = 123  # ID CANAL QUE VAI OS APPEALS #
STAFF_ROLE_ID = 123      # ID CARGO STAFF (SO COM ESSE CARGO TEM PERM DE ACEITAR OU RECUSAR APPEAL) #
# ==============================

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bot ligado como {bot.user}")

# ==============================
# Botões Aceitar / Recusar
# ==============================
class AppealButtons(discord.ui.View):

    @discord.ui.button(label="✅ Aceitar", style=discord.ButtonStyle.green)
    async def aceitar(self, interaction: discord.Interaction, button: discord.ui.Button):
        if STAFF_ROLE_ID not in [role.id for role in interaction.user.roles]:
            await interaction.response.send_message("❌ Você não tem permissão.", ephemeral=True)
            return

        embed = interaction.message.embeds[0]
        embed.color = discord.Color.green()
        embed.title = "✅ Appeal Aceito"
        embed.add_field(name="👤 Staff responsável", value=interaction.user.mention, inline=False)

        await interaction.message.edit(embed=embed, view=None)

        # DM para o usuário
        user_mention = embed.fields[0].value
        user_id = int(user_mention.strip('<@!>'))
        user = bot.get_user(user_id)

        if user:
            skin_url = f"https://minotar.net/avatar/{embed.fields[1].value}/100.png"
            dm_embed = discord.Embed(
                title="✅ Seu appeal foi aceito!",
                description="Parabéns, sua punição foi revertida. Qualquer dúvida, entre em contato com a staff.",
                color=discord.Color.green()
            )
            dm_embed.set_thumbnail(url=skin_url)
            agora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
            dm_embed.set_footer(text=f"Ação realizada em: {agora}")
            try:
                await user.send(embed=dm_embed)
            except:
                pass

        await interaction.response.send_message("Appeal aceito.", ephemeral=True)

    @discord.ui.button(label="❌ Recusar", style=discord.ButtonStyle.red)
    async def recusar(self, interaction: discord.Interaction, button: discord.ui.Button):
        if STAFF_ROLE_ID not in [role.id for role in interaction.user.roles]:
            await interaction.response.send_message("❌ Você não tem permissão.", ephemeral=True)
            return

        await interaction.response.send_message(
            "Selecione o motivo da recusa do appeal:",
            view=RecusaSelectMenu(interaction.message, interaction.user),
            ephemeral=True
        )

# ==============================
# Select Menu Recusa
# ==============================
class RecusaSelect(discord.ui.Select):
    def __init__(self, appeal_message, staff_user):
        options = [
            discord.SelectOption(label="Falta de provas", description="O usuário não enviou provas suficientes."),
            discord.SelectOption(label="Decisão final da staff", description="Decisão final da equipe."),
            discord.SelectOption(label="Incompleto", description="O appeal foi enviado incompleto.")
        ]
        super().__init__(placeholder="Escolha o motivo da recusa", min_values=1, max_values=1, options=options)
        self.appeal_message = appeal_message
        self.staff_user = staff_user

    async def callback(self, interaction: discord.Interaction):
        motivo_escolhido = self.values[0]

        embed = self.appeal_message.embeds[0]
        embed.color = discord.Color.red()
        embed.title = "❌ Appeal Recusado"
        embed.add_field(name="👤 Staff responsável", value=self.staff_user.mention, inline=False)

        await self.appeal_message.edit(embed=embed, view=None)

        # DM para o usuário
        user_mention = embed.fields[0].value
        user_id = int(user_mention.strip('<@!>'))
        user = bot.get_user(user_id)

        if user:
            skin_url = f"https://minotar.net/avatar/{embed.fields[1].value}/100.png"
            agora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

            descricao = (
                f"Olá {user.mention}, sua punição foi mantida após análise.\n\n"
                f"📝 Motivo da negação:\n{motivo_escolhido}\n\n"
                f"🛒 Caso queira adquirir unban/unmute, acesse: SEU SITE\n\n"
                f"🔴 Appeal negado pela staff em: {agora}"
            )

            dm_embed = discord.Embed(
                title="❌ Appeal Negado",
                description=descricao,
                color=discord.Color.red()
            )
            dm_embed.set_thumbnail(url=skin_url)

            try:
                await user.send(embed=dm_embed)
            except:
                pass

        await interaction.response.send_message(f"Appeal recusado com motivo: **{motivo_escolhido}**", ephemeral=True)

class RecusaSelectMenu(discord.ui.View):
    def __init__(self, appeal_message, staff_user):
        super().__init__(timeout=None)
        self.add_item(RecusaSelect(appeal_message, staff_user))

# ==============================
# Formulário de Appeal
# ==============================
class AppealModal(discord.ui.Modal, title="Appeal de punição"):

    nickname = discord.ui.TextInput(
        label="Nickname no servidor",  # apenas nickname
        style=discord.TextStyle.short,
        required=True
    )

    motivo = discord.ui.TextInput(
        label="Motivo da punição",
        style=discord.TextStyle.short,
        required=True
    )

    explicacao = discord.ui.TextInput(
        label="Explique o motivo do seu appeal",
        style=discord.TextStyle.paragraph,
        required=True
    )

    clip = discord.ui.TextInput(
        label="Tem algum clip? (link)",
        style=discord.TextStyle.short,
        required=False
    )

    async def on_submit(self, interaction: discord.Interaction):
        channel = bot.get_channel(APPEAL_CHANNEL_ID)

        # Embed bonito para staff
        embed = discord.Embed(
            title="📩 Novo Appeal",
            description="Um novo appeal foi enviado! 🎯",
            color=discord.Color.orange(),
        )

        skin_url = f"https://minotar.net/avatar/{self.nickname.value}/100.png"
        embed.set_thumbnail(url=skin_url)

        # Campos inline para organização
        embed.add_field(name="👤 Usuário", value=interaction.user.mention, inline=True)
        embed.add_field(name="🏷 Nickname", value=self.nickname.value, inline=True)
        embed.add_field(name="⏱ Enviado em", value=datetime.datetime.now().strftime("%d/%m/%Y %H:%M"), inline=True)

        embed.add_field(name="⚠ Motivo da punição", value=self.motivo.value, inline=False)
        embed.add_field(name="📝 Motivo do appeal", value=self.explicacao.value, inline=False)
        embed.add_field(name="🎥 Clip", value=self.clip.value if self.clip.value else "Nenhum", inline=False)

        await channel.send(embed=embed, view=AppealButtons())

        # DM para o usuário
        dm_embed = discord.Embed(
            title="✅ Appeal Enviado com Sucesso",
            description=(
                "Seu appeal foi enviado com sucesso!\n\n"
                "📌 O prazo para análise e resposta é de até 72h.\n"
                "⏳ Agradecemos pela paciência.\n\n"
                "🕒 Acompanhe aqui na DM as atualizações do seu appeal."
            ),
            color=discord.Color.green()
        )
        dm_embed.set_thumbnail(url=skin_url)

        agora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
        dm_embed.set_footer(text=f"Enviado em: {agora}")

        try:
            await interaction.user.send(embed=dm_embed)
        except:
            pass

        await interaction.response.send_message(
            "✅ Appeal enviado! Verifique sua DM para mais informações.", ephemeral=True
        )

# ==============================
# Comando /appeal
# ==============================
@bot.tree.command(name="appeal", description="Enviar appeal de punição")
async def appeal(interaction: discord.Interaction):
    await interaction.response.send_modal(AppealModal())

# ==============================
# Rodar Bot
# ==============================
bot.run("SEU_TOKEN_AQUI")