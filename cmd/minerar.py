import discord
from discord.ext import commands
from datetime import datetime
from database import get_user_data, update_user_data

class Minerar(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="minerar")
    async def minerar(self, ctx):
        user = get_user_data(ctx.author.id)

        user.setdefault("btc", 0)
        user.setdefault("gpus", [])
        user.setdefault("asics", [])

        agora = datetime.utcnow()

        # ===============================
        # VERIFICA SE JÁ ESTÁ MINERANDO
        # ===============================
        minerando = False

        for gpu in user["gpus"]:
            if gpu.get("minerando_desde"):
                minerando = True
                break

        for asic in user["asics"]:
            if asic.get("minerando_desde"):
                minerando = True
                break

        # ===============================
        # DESLIGAR MINERAÇÃO
        # ===============================
        if minerando:
            btc_ganho = 0.0
            gpus_ativas = 0
            asics_ativas = 0

            # ---------- GPUs ----------
            for gpu in user["gpus"]:
                inicio = gpu.get("minerando_desde")
                if not inicio:
                    continue

                inicio = datetime.fromisoformat(inicio)
                minutos = (agora - inicio).total_seconds() / 60

                btc_hora = gpu.get("btc_hora", 0)
                btc_min = btc_hora / 60
                ganho = btc_min * minutos
                btc_ganho += ganho

                gpu["vida_restante"] = max(
                    0,
                    gpu.get("vida_restante", 0) - int(minutos / 60)
                )

                gpu["minerando_desde"] = None
                gpus_ativas += 1

            # ---------- ASICs ----------
            for asic in user["asics"]:
                inicio = asic.get("minerando_desde")
                if not inicio:
                    continue

                inicio = datetime.fromisoformat(inicio)
                minutos = (agora - inicio).total_seconds() / 60

                btc_min = asic.get("btc_min", 0)
                ganho = btc_min * minutos
                btc_ganho += ganho

                asic["vida_restante"] = max(
                    0,
                    asic.get("vida_restante", 0) - int(minutos)
                )

                asic["minerando_desde"] = None
                asics_ativas += 1

            user["btc"] += btc_ganho
            update_user_data(ctx.author.id, user)

            embed = discord.Embed(
                title="⏸️ Mineração pausada",
                color=discord.Color.orange()
            )
            embed.add_field(
                name="⛏️ Equipamentos usados",
                value=f"🖥️ GPUs: **{gpus_ativas}**\n⚙️ ASICs: **{asics_ativas}**",
                inline=False
            )
            embed.add_field(
                name="₿ BTC ganho",
                value=f"`{btc_ganho:.8f}`",
                inline=True
            )
            embed.add_field(
                name="💰 Saldo BTC",
                value=f"`{user['btc']:.8f}`",
                inline=True
            )

            await ctx.send(embed=embed)
            return

        # ===============================
        # LIGAR MINERAÇÃO
        # ===============================
        gpus_ligadas = 0
        asics_ligadas = 0

        for gpu in user["gpus"]:
            if gpu.get("vida_restante", 0) > 0:
                gpu["minerando_desde"] = agora.isoformat()
                gpus_ligadas += 1

        for asic in user["asics"]:
            if asic.get("vida_restante", 0) > 0:
                asic["minerando_desde"] = agora.isoformat()
                asics_ligadas += 1

        if gpus_ligadas == 0 and asics_ligadas == 0:
            await ctx.send("❌ Você não tem equipamentos funcionais para minerar.")
            return

        update_user_data(ctx.author.id, user)

        embed = discord.Embed(
            title="⛏️ Mineração iniciada!",
            color=discord.Color.green()
        )
        embed.add_field(
            name="🖥️ GPUs ativas",
            value=str(gpus_ligadas),
            inline=True
        )
        embed.add_field(
            name="⚙️ ASICs ativas",
            value=str(asics_ligadas),
            inline=True
        )
        embed.add_field(
            name="📈 Status",
            value="BTC será acumulado com o tempo",
            inline=False
        )

        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Minerar(bot))
