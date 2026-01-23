import discord
from discord.ext import commands
from database import get_user_data, update_user_data
from config import GPUS, ASICS

class Vender(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="vender")
    async def vender(self, ctx, tipo: str, *, nome: str):
        user = get_user_data(ctx.author.id)
        user.setdefault("reais", 0)

        tipo = tipo.lower()

        # ===============================
        # VENDER GPU
        # ===============================
        if tipo == "gpu":
            user.setdefault("gpus", [])

            for i, gpu in enumerate(user["gpus"]):
                if gpu["nome"].lower() == nome.lower():
                    preco = GPUS.get(gpu["nome"], {}).get("preco")

                    if not preco:
                        await ctx.send("❌ GPU sem preço definido.")
                        return

                    valor = int(preco * 0.7)  # 70% revenda
                    user["reais"] += valor
                    user["gpus"].pop(i)

                    update_user_data(ctx.author.id, user)
                    await ctx.send(f"💸 GPU **{gpu['nome']}** vendida por **R$ {valor:,}**")
                    return

            await ctx.send("❌ Você não possui essa GPU.")
            return

        # ===============================
        # VENDER ASIC
        # ===============================
        if tipo == "asic":
            user.setdefault("asics", [])

            for i, asic in enumerate(user["asics"]):
                if asic["nome"].lower() == nome.lower():
                    preco = ASICS.get(asic["nome"], {}).get("preco")

                    if not preco:
                        await ctx.send("❌ ASIC sem preço definido.")
                        return

                    valor = int(preco * 0.7)
                    user["reais"] += valor
                    user["asics"].pop(i)

                    update_user_data(ctx.author.id, user)
                    await ctx.send(f"🏭 ASIC **{asic['nome']}** vendida por **R$ {valor:,}**")
                    return

            await ctx.send("❌ Você não possui esse ASIC.")
            return

        # ===============================
        # VENDER CARRO
        # ===============================
        if tipo == "carro":
            user.setdefault("carros", [])

            for i, carro in enumerate(user["carros"]):
                if carro.lower() == nome.lower():
                    valor = 50000  # valor fixo ou tabela
                    user["reais"] += valor
                    user["carros"].pop(i)

                    update_user_data(ctx.author.id, user)
                    await ctx.send(f"🚗 Carro **{carro}** vendido por **R$ {valor:,}**")
                    return

            await ctx.send("❌ Você não possui esse carro.")
            return

        # ===============================
        # VENDER MANSÃO
        # ===============================
        if tipo == "mansao":
            user.setdefault("mansoes", [])

            for i, mansao in enumerate(user["mansoes"]):
                if mansao.lower() == nome.lower():
                    valor = 250000
                    user["reais"] += valor
                    user["mansoes"].pop(i)

                    update_user_data(ctx.author.id, user)
                    await ctx.send(f"🏰 Mansão **{mansao}** vendida por **R$ {valor:,}**")
                    return

            await ctx.send("❌ Você não possui essa mansão.")
            return

        await ctx.send("❌ Tipo inválido. Use: gpu | asic | carro | mansao")

async def setup(bot):
    await bot.add_cog(Vender(bot))
