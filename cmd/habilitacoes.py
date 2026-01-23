import discord
from discord.ext import commands
import asyncio
import random
from database import get_user_data, update_user_data

CUSTO = 2.5
TEMPO = 300  # 5 minutos
FALHA = 0.10

class Habilitacoes(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="carteira")
    async def carteira(self, ctx):
        user = get_user_data(ctx.author.id)

        user.setdefault('reais', 0)
        user.setdefault('carteira', False)
        user.setdefault('processo_carteira', False)

        if user['carteira']:
            await ctx.send("✅ Você já possui carteira de motorista.")
            return

        if user['processo_carteira']:
            await ctx.send("⏳ Você já está tirando a carteira, aguarde finalizar.")
            return

        if user['reais'] < CUSTO:
            await ctx.send("❌ Você precisa de **R$ 2,50**.")
            return

        user['processo_carteira'] = True
        update_user_data(ctx.author.id, user)

        await ctx.send("🪪 Iniciando processo da carteira...\n⏳ Aguarde **5 minutos**")

        await asyncio.sleep(TEMPO)

        user = get_user_data(ctx.author.id)
        user['processo_carteira'] = False
        user['reais'] -= CUSTO

        if random.random() < FALHA:
            await ctx.send("❌ Você **reprovou** no exame de motorista.")
        else:
            user['carteira'] = True
            await ctx.send("✅ **Carteira de motorista aprovada!** 🪪")

        update_user_data(ctx.author.id, user)

    @commands.command(name="faculdade")
    async def faculdade(self, ctx):
        user = get_user_data(ctx.author.id)

        user.setdefault('reais', 0)
        user.setdefault('faculdade_ti', False)
        user.setdefault('processo_faculdade', False)

        if user['faculdade_ti']:
            await ctx.send("🎓 Você já concluiu a **Faculdade de TI**.")
            return

        if user['processo_faculdade']:
            await ctx.send("⏳ Você já está fazendo a faculdade, aguarde finalizar.")
            return

        if user['reais'] < CUSTO:
            await ctx.send("❌ Você precisa de **R$ 2,50**.")
            return

        user['processo_faculdade'] = True
        update_user_data(ctx.author.id, user)

        await ctx.send("🎓 Iniciando prova da Faculdade de TI...\n⏳ Aguarde **5 minutos**")

        await asyncio.sleep(TEMPO)

        user = get_user_data(ctx.author.id)
        user['processo_faculdade'] = False
        user['reais'] -= CUSTO

        if random.random() < FALHA:
            await ctx.send("❌ Você **não passou** na faculdade.")
        else:
            user['faculdade_ti'] = True
            await ctx.send("🎉 **Faculdade de TI concluída com sucesso!** 🎓")

        update_user_data(ctx.author.id, user)

async def setup(bot):
    await bot.add_cog(Habilitacoes(bot))
