import discord
from discord.ext import commands
import random
import time
from database import get_user_data, update_user_data
from config import PRECO_CC

class CC(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.tentativas = {}  # user_id: [timestamps]

    @commands.command(name='cc')
    async def cc(self, ctx):
        uid = ctx.author.id
        agora = time.time()

        user = get_user_data(uid)

        # GARANTIAS
        user.setdefault('reais', 0)
        user.setdefault('total_cc', 0)
        user.setdefault('prisoes', 0)

        # ===============================
        # CONTROLE DE SPAM (5s)
        # ===============================
        tent = self.tentativas.get(uid, [])
        tent = [t for t in tent if agora - t < 5]

        tent.append(agora)
        self.tentativas[uid] = tent

        if len(tent) >= 3:
            user['prisoes'] += 1
            self.tentativas[uid] = []

            if user['prisoes'] >= 3:
                user['reais'] = 0
                user['prisoes'] = 0
                update_user_data(uid, user)
                await ctx.send("🚓 **3ª prisão! Todo seu dinheiro foi confiscado!**")
                return

            update_user_data(uid, user)
            await ctx.send("🚓 **Preso por tentativa de golpe em sequência!**")
            return

        # ===============================
        # COOLDOWN SIMPLES
        # ===============================
        if len(tent) > 1:
            await ctx.send("⏳ Aguarde 5 segundos para tentar novamente.")
            return

        # ===============================
        # SALDO
        # ===============================
        if user['reais'] < PRECO_CC:
            await ctx.send(f'❌ Você precisa de **R$ {PRECO_CC:.2f}** para comprar um CC.')
            return

        # ===============================
        # PRISÃO (10%)
        # ===============================
        if random.random() < 0.10:
            user['prisoes'] += 1
            user['reais'] -= PRECO_CC

            perdeu = False
            if user['prisoes'] >= 3:
                user['reais'] = 0
                user['prisoes'] = 0
                perdeu = True

            update_user_data(uid, user)

            msg = '🚓 **VOCÊ FOI PRESO COM O CC!**'
            if perdeu:
                msg += '\n💸 **3ª prisão! Dinheiro confiscado!**'

            await ctx.send(msg)
            return

        # ===============================
        # COMPRA NORMAL
        # ===============================
        user['reais'] -= PRECO_CC

        premios = [
            (200, 30),
            (500, 25),
            (1000, 20),
            (2000, 12),
            (5000, 8),
            (10000, 4),
            (20000, 1),
        ]

        total = sum(p for _, p in premios)
        r = random.randint(1, total)

        ganho = 200
        acc = 0
        for valor, peso in premios:
            acc += peso
            if r <= acc:
                ganho = valor
                break

        # 🔥 AQUI É O PONTO CRÍTICO
        user['reais'] += ganho
        user['total_cc'] += 1

        update_user_data(uid, user)

        embed = discord.Embed(
            title='🃏 CC realizado com sucesso',
            color=discord.Color.green()
        )
        embed.add_field(name='💰 Ganho', value=f'R$ {ganho:,}', inline=True)
        embed.add_field(name='💸 Custo', value=f'R$ {PRECO_CC:.2f}', inline=True)
        embed.add_field(name='🚔 Prisões', value=user['prisoes'], inline=True)
        embed.add_field(name='💵 Saldo', value=f'R$ {user["reais"]:,}', inline=True)
        embed.set_footer(text='⚠️ Simulação / RP')

        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(CC(bot))
