import discord
from discord.ext import commands
from database import get_user_data, save_user_data

CARROS = {
    "Toyota Corolla": 200_000,
    "BMW M3": 300_000,
    "Porsche 911": 1_000_000,
    "Lamborghini Aventador": 10_000_000,
    "Ferrari SP3 Daytona": 100_000_000
}

MANSOES = {
    "Campos do Jordão": 5_000_000,
    "Brasília": 8_000_000,
    "Paris": 20_000_000,
    "Miami": 30_000_000,
    "Turks & Caicos": 80_000_000
}

class Lazer(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # ======================
    # 📜 LOJA DE LAZER
    # ======================
    @commands.command(name="lazer")
    async def lazer(self, ctx):
        embed = discord.Embed(
            title="🏖️ Lazer & Luxo",
            description="Compre carros de luxo e mansões exclusivas",
            color=discord.Color.gold()
        )

        carros_txt = "\n".join(
            [f"🚗 **{nome}** — R$ {preco:,}" for nome, preco in CARROS.items()]
        )
        mansoes_txt = "\n".join(
            [f"🏰 **{nome}** — R$ {preco:,}" for nome, preco in MANSOES.items()]
        )

        embed.add_field(name="🚗 Carros", value=carros_txt, inline=False)
        embed.add_field(name="🏰 Mansões", value=mansoes_txt, inline=False)

        embed.set_footer(text="Use ?comprarcarro ou ?comprarmansao")
        await ctx.send(embed=embed)

    # ======================
    # 🚗 COMPRAR CARRO
    # ======================
    @commands.command(name="comprarcarro")
    async def comprar_carro(self, ctx, *, nome: str):
        user = ctx.author
        user_data = get_user_data(user.id)

        if nome not in CARROS:
            await ctx.send("❌ Carro não encontrado. Use `?lazer`.")
            return

        preco = CARROS[nome]

        if user_data['reais'] < preco:
            await ctx.send("❌ Você não tem dinheiro suficiente.")
            return

        user_data.setdefault("carros", [])

        if nome in user_data["carros"]:
            await ctx.send("⚠️ Você já possui esse carro.")
            return

        user_data['reais'] -= preco
        user_data["carros"].append(nome)

        save_user_data(user.id, user_data)

        await ctx.send(
            f"🚗 **Compra realizada!**\n"
            f"Você comprou **{nome}** por **R$ {preco:,}**"
        )

    # ======================
    # 🏰 COMPRAR MANSÃO
    # ======================
    @commands.command(name="comprarmansao")
    async def comprar_mansao(self, ctx, *, nome: str):
        user = ctx.author
        user_data = get_user_data(user.id)

        if nome not in MANSOES:
            await ctx.send("❌ Mansão não encontrada. Use `?lazer`.")
            return

        preco = MANSOES[nome]

        if user_data['reais'] < preco:
            await ctx.send("❌ Você não tem dinheiro suficiente.")
            return

        user_data.setdefault("mansoes", [])

        if nome in user_data["mansoes"]:
            await ctx.send("⚠️ Você já possui essa mansão.")
            return

        user_data['reais'] -= preco
        user_data["mansoes"].append(nome)

        save_user_data(user.id, user_data)

        await ctx.send(
            f"🏰 **Compra realizada!**\n"
            f"Você comprou uma mansão em **{nome}** por **R$ {preco:,}**"
        )

async def setup(bot):
    await bot.add_cog(Lazer(bot))
