import discord
from discord.ext import commands
import time
from database import get_user_data, update_user_data

FIANCA_VALOR = 1000
TEMPO_PRISAO = 600  # 10 minutos

class Fianca(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='fianca')
    async def pagar_fianca(self, ctx):
        user = get_user_data(ctx.author.id)

        if not user.get('preso'):
            await ctx.send('❌ Você não está preso.')
            return

        if user['reais'] < FIANCA_VALOR:
            await ctx.send(f'❌ Você precisa de **R$ {FIANCA_VALOR}** para pagar a fiança.')
            return

        user['reais'] -= FIANCA_VALOR
        user['preso'] = False
        user['preso_desde'] = 0

        update_user_data(ctx.author.id, user)

        await ctx.send('💸 Fiança paga! Você foi libertado.')

async def setup(bot):
    await bot.add_cog(Fianca(bot))
