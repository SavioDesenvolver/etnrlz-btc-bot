import discord
from discord.ext import commands
from database import get_user_data, update_user_data
from cmd.asic import ASICS

class ComprarASIC(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="comprarasic")
    async def comprarasic(self, ctx, modelo: str):
        user = get_user_data(ctx.author.id)
        user.setdefault("asics", [])

        modelo = modelo.lower()
        if modelo not in ASICS:
            await ctx.send("❌ Modelo inválido. Use `?asic`.")
            return

        a = ASICS[modelo]

        if user["reais"] < a["preco"]:
            await ctx.send("❌ Dinheiro insuficiente.")
            return

        user["reais"] -= a["preco"]
        user["asics"].append({
            "nome": a["nome"],
            "btc_min": a["btc_min"],
            "vida_restante": a["vida"],
            "minerando_desde": None
        })

        update_user_data(ctx.author.id, user)

        await ctx.send(
            f"🏭 **{a['nome']} comprado!**\n"
            f"₿ {a['btc_min']} BTC por minuto"
        )

async def setup(bot):
    await bot.add_cog(ComprarASIC(bot))
