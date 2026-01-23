import discord
from discord.ext import commands
from database import get_user_data, update_user_data

BTC_VALOR = 400_000

class Bitcoin(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # =========================
    # VER SALDO BTC
    # =========================
    @commands.command(name="btc")
    async def btc(self, ctx):
        user_data = get_user_data(ctx.author.id)

        user_data.setdefault('btc', 0)
        user_data.setdefault('reais', 0)

        embed = discord.Embed(
            title='₿ Carteira Bitcoin',
            color=discord.Color.orange()
        )

        embed.add_field(
            name='₿ BTC',
            value=f'{user_data["btc"]:.8f} BTC',
            inline=True
        )

        embed.add_field(
            name='💰 Valor estimado',
            value=f'R$ {(user_data["btc"] * BTC_VALOR):,.2f}',
            inline=True
        )

        embed.set_footer(text='💱 1 BTC = R$ 400.000')

        await ctx.send(embed=embed)

    # =========================
    # VENDER BTC
    # =========================
    @commands.command(name="venderbtc")
    async def vender_btc(self, ctx, quantidade: float):
        user_data = get_user_data(ctx.author.id)

        user_data.setdefault('btc', 0)
        user_data.setdefault('reais', 0)

        if quantidade <= 0:
            await ctx.send("❌ Quantidade inválida.")
            return

        if user_data['btc'] < quantidade:
            await ctx.send("❌ Você não tem BTC suficiente.")
            return

        valor = quantidade * BTC_VALOR

        user_data['btc'] -= quantidade
        user_data['reais'] += valor

        update_user_data(ctx.author.id, user_data)

        embed = discord.Embed(
            title='💱 BTC Vendido',
            color=discord.Color.green()
        )
        embed.add_field(name='📉 BTC vendido', value=f'{quantidade:.8f}', inline=True)
        embed.add_field(name='💰 Recebido', value=f'R$ {valor:,.2f}', inline=True)
        embed.add_field(name='💵 Saldo', value=f'R$ {user_data["reais"]:,.2f}', inline=True)

        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Bitcoin(bot))
