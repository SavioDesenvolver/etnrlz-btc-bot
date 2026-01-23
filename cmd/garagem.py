import discord
from discord.ext import commands
from database import get_user_data

class Garagem(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="garagem")
    async def garagem(self, ctx, membro: discord.Member = None):
        alvo = membro or ctx.author
        user = get_user_data(alvo.id)

        user.setdefault("gpus", [])
        user.setdefault("asics", [])
        user.setdefault("carros", [])
        user.setdefault("mansoes", [])

        embed = discord.Embed(
            title=f"🚗 Garagem & Patrimônio de {alvo.name}",
            color=discord.Color.blue()
        )
        embed.set_thumbnail(url=alvo.display_avatar.url)

        # ===============================
        # GPUs
        # ===============================
        if user["gpus"]:
            gpus = []
            for gpu in user["gpus"]:
                status = "⛏️" if gpu.get("minerando_desde") else "💤"
                gpus.append(
                    f"**{gpu['nome']}** — 🔧 {gpu['vida_restante']}h {status}"
                )
            embed.add_field(
                name="🖥️ GPUs",
                value="\n".join(gpus),
                inline=False
            )
        else:
            embed.add_field(
                name="🖥️ GPUs",
                value="Nenhuma GPU",
                inline=False
            )

        # ===============================
        # ASICs
        # ===============================
        if user["asics"]:
            asics = []
            for asic in user["asics"]:
                status = "⛏️" if asic.get("minerando_desde") else "💤"
                asics.append(
                    f"**{asic['nome']}** — ₿ {asic['btc_min']} BTC/min {status}"
                )
            embed.add_field(
                name="🏭 ASICs",
                value="\n".join(asics),
                inline=False
            )
        else:
            embed.add_field(
                name="🏭 ASICs",
                value="Nenhum ASIC",
                inline=False
            )

        # ===============================
        # Carros
        # ===============================
        if user["carros"]:
            embed.add_field(
                name="🏎️ Carros",
                value="\n".join([f"🚘 {c}" for c in user["carros"]]),
                inline=False
            )
        else:
            embed.add_field(
                name="🏎️ Carros",
                value="Nenhum carro",
                inline=False
            )

        # ===============================
        # Mansões
        # ===============================
        if user["mansoes"]:
            embed.add_field(
                name="🏰 Mansões",
                value="\n".join([f"🏠 {m}" for m in user["mansoes"]]),
                inline=False
            )
        else:
            embed.add_field(
                name="🏰 Mansões",
                value="Nenhuma mansão",
                inline=False
            )

        # dica só pra quem está vendo a própria garagem
        if alvo.id == ctx.author.id:
            embed.set_footer(
                text="💡 Use ?vender <gpu|asic|carro|mansao> <nome>"
            )

        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Garagem(bot))
