import discord
from discord.ext import commands
import time
import random
from database import get_user_data, update_user_data
from config import COOLDOWN_TRAFICO, GANHO_TRAFICO

class Trafico(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='trafico', aliases=['traficar'])
    async def trafico(self, ctx):
        user_data = get_user_data(ctx.author.id)

        # Campos garantidos
        user_data.setdefault('reais', 0)
        user_data.setdefault('ultimo_trafico', 0)
        user_data.setdefault('total_trafico', 0)
        user_data.setdefault('prisoes', 0)

        agora = time.time()

        # Cooldown
        if agora - user_data['ultimo_trafico'] < COOLDOWN_TRAFICO:
            restante = int(COOLDOWN_TRAFICO - (agora - user_data['ultimo_trafico']))
            m, s = divmod(restante, 60)
            await ctx.send(f'⏰ Aguarde **{m}m {s}s** para tentar novamente.')
            return

        # Chance de prisão (25%)
        if random.random() < 0.25:
            user_data['ultimo_trafico'] = agora
            user_data['prisoes'] += 1

            perdeu_tudo = False
            if user_data['prisoes'] >= 3:
                user_data['reais'] = 0
                user_data['prisoes'] = 0
                perdeu_tudo = True

            update_user_data(ctx.author.id, user_data)

            msg = '🚔 **VOCÊ FOI PRESO NO TRÁFICO!**'
            if perdeu_tudo:
                msg += '\n💸 **3ª prisão! Todo seu dinheiro foi confiscado!**'

            await ctx.send(msg)
            return

        # Sucesso
        user_data['reais'] += GANHO_TRAFICO
        user_data['ultimo_trafico'] = agora
        user_data['total_trafico'] += 1

        update_user_data(ctx.author.id, user_data)

        embed = discord.Embed(
            title='💊 Tráfico Concluído',
            description='Entrega feita com sucesso.',
            color=discord.Color.dark_red()
        )
        embed.add_field(name='💰 Ganho', value=f'R$ {GANHO_TRAFICO:.2f}', inline=True)
        embed.add_field(name='🚔 Prisões', value=user_data['prisoes'], inline=True)
        embed.add_field(name='💵 Saldo', value=f'R$ {user_data["reais"]:.2f}', inline=True)
        embed.set_footer(text='⚠️ RPG / simulação')

        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Trafico(bot))
