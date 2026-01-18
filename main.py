import discord
import os
from discord.ext import commands
from discord.ui import Button, View
from keep_alive import keep_alive

# 【重要】トークンはコードに直接書きません
# Renderの「環境変数」から読み込む設定です
TOKEN = os.getenv("DISCORD_TOKEN")

# ボットの設定
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix='!', intents=intents)

# 起動時の処理
@bot.event
async def on_ready():
    print(f'{bot.user} としてログインしました！')
    try:
        synced = await bot.tree.sync()
        print(f'{len(synced)} 個のコマンドを同期しました')
    except Exception as e:
        print(e)

# 募集に参加するためのボタンクラス
class JoinButton(Button):
    def __init__(self, role_name):
        super().__init__(style=discord.ButtonStyle.green, label="参加する！")
        self.role_name = role_name

    async def callback(self, interaction: discord.Interaction):
        user = interaction.user
        await interaction.response.send_message(f'{user.mention} さんが **{self.role_name}** の募集に参加しました！', allowed_mentions=discord.AllowedMentions.all())

# 募集コマンド
@bot.tree.command(name="recruit", description="ゲームの募集パネルを作ります")
@discord.app_commands.describe(game="ゲーム名", mood="温度感（例：ガチ、まったり、練習）")
async def recruit(interaction: discord.Interaction, game: str, mood: str):
    embed = discord.Embed(
        title=f"🎮 {game} 募集中！",
        description=f"**今の温度感：** {mood}\n\nこのスタイルで遊べる人、ボタンを押して集合！",
        color=discord.Color.green() # アイコンに合わせて緑にしました
    )
    embed.add_field(name="募集主", value=interaction.user.mention, inline=True)
    embed.set_footer(text="VibeMatch Bot")

    view = View()
    view.add_item(JoinButton(f"{game}（{mood}）"))

    await interaction.response.send_message(embed=embed, view=view)

# ウェブサーバーを起動してからボットを起動
keep_alive()

# トークンがある場合のみ起動（エラー防止）
if TOKEN:
    bot.run(TOKEN)
else:
    print("トークンが見つかりません。環境変数を設定してください。")