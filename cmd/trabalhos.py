import discord
from discord.ext import commands
import time
import random
from database import get_user_data, update_user_data

COOLDOWN = 40  # 40 segundos para todos

class Trabalhos(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # ======================
    # UBER
    # ======================
    @commands.command(name="uber")
    async def uber(self, ctx):
        user = get_user_data(ctx.author.id)

        user.setdefault('carteira', False)
        user.setdefault('ultimo_uber', 0)
        user.setdefault('reais', 0)

        if not user['carteira']:
            await ctx.send("❌ Você precisa de carteira de motorista.")
            return

        agora = time.time()
        if agora - user['ultimo_uber'] < COOLDOWN:
            await ctx.send("⏰ Aguarde **40 segundos** para rodar Uber novamente.")
            return

        ganho = random.randint(20, 100)
        user['reais'] += ganho
        user['ultimo_uber'] = agora

        update_user_data(ctx.author.id, user)

        await ctx.send(f"🚗 Uber concluído! Você ganhou **R$ {ganho}**")

    # ======================
    # TI
    # ======================
    @commands.command(name="ti")
    async def ti(self, ctx):
        user = get_user_data(ctx.author.id)

        user.setdefault('faculdade_ti', False)
        user.setdefault('ultimo_ti', 0)
        user.setdefault('reais', 0)

        if not user['faculdade_ti']:
            await ctx.send("❌ Você precisa da faculdade de TI.")
            return

        agora = time.time()
        if agora - user['ultimo_ti'] < COOLDOWN:
            await ctx.send("⏰ Aguarde **40 segundos** para trabalhar em TI.")
            return

        ganho = random.randint(1000, 4000)
        user['reais'] += ganho
        user['ultimo_ti'] = agora

        update_user_data(ctx.author.id, user)

        await ctx.send(f"💻 Trabalho em TI concluído! Você ganhou **R$ {ganho}**")

    # ======================
    # PROGRAMADOR
    # ======================
    @commands.command(name="programar")
    async def programar(self, ctx):
        user = get_user_data(ctx.author.id)

        user.setdefault('pontos_prog', 0)
        user.setdefault('ultimo_prog', 0)

        agora = time.time()
        if agora - user['ultimo_prog'] < COOLDOWN:
            await ctx.send("⏰ Aguarde **40 segundos** para programar novamente.")
            return

        pontos = random.randint(1, 5)
        user['pontos_prog'] += pontos
        user['ultimo_prog'] = agora

        update_user_data(ctx.author.id, user)

        await ctx.send(
            f"🧑‍💻 Programação concluída!\n"
            f"⭐ Pontos ganhos: **{pontos}**\n"
            f"📊 Total: {user['pontos_prog']}"
        )

    # ======================
    # VENDER PLATAFORMA
    # ======================
    @commands.command(name="vendertigrinho")
    async def vender_tigrinho(self, ctx):
        user = get_user_data(ctx.author.id)

        user.setdefault('pontos_prog', 0)
        user.setdefault('reais', 0)

        if user['pontos_prog'] < 100:
            await ctx.send("❌ Você precisa de **100 pontos de programação**.")
            return

        if random.random() < 0.01:
            user['reais'] += 250_000_000
            user['pontos_prog'] = 0
            update_user_data(ctx.author.id, user)
            await ctx.send("💸🔥 SUA PLATAFORMA FOI VENDIDA POR **R$ 250.000.000**!")
        else:
            await ctx.send("❌ Ninguém quis comprar sua plataforma ainda.")

async def setup(bot):
    await bot.add_cog(Trabalhos(bot))
