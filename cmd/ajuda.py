import discord
from discord.ext import commands

class Ajuda(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name='ajuda')
    async def ajuda(self, ctx):
        embed = discord.Embed(
            title='📚 Ajuda — Bot Economia, BTC & Mineração',
            description=(
                'Bem-vindo ao **simulador econômico** 💸\n'
                'Trabalhe, estude, mine Bitcoin, compre ASICs, construa farms e fique rico!'
            ),
            color=discord.Color.purple()
        )

        # ===============================
        # Trabalhos
        # ===============================
        embed.add_field(
            name='💼 Trabalhos',
            value=(
                '`?uber` → Trabalhar como Uber\n'
                '• Ganho: **R$20 a R$100**\n'
                '• Cooldown: **5 minutos**\n'
                '• Requer **Carteira de motorista**\n\n'
                '`?ti` → Trabalhar com TI\n'
                '• Ganho: **R$1.000 a R$4.000**\n'
                '• Cooldown: **10 minutos**\n'
                '• Requer **Faculdade de TI**\n\n'
                '`?programar` → Programar\n'
                '• Gera **pontos de programação**'
            ),
            inline=False
        )

        # ===============================
        # Documentos / Estudos
        # ===============================
        embed.add_field(
            name='🎓 Documentos & Estudos',
            value=(
                '`?carteira` → Tirar carteira de motorista\n'
                '• Custo: **R$2.500**\n'
                '• Tempo: **5 minutos**\n'
                '• **10% chance de reprovar**\n\n'
                '`?faculdade` → Faculdade de TI\n'
                '• Custo: **R$2.500**\n'
                '• Tempo: **5 minutos**\n'
                '• **10% chance de reprovar**'
            ),
            inline=False
        )

        # ===============================
        # Mineração GPU
        # ===============================
        embed.add_field(
            name='🖥️ Mineração com GPU',
            value=(
                '`?loja` → Ver GPUs disponíveis\n'
                '`?comprar <GPU>` → Comprar GPU\n'
                '`?minerar` → Iniciar / parar mineração\n\n'
                '• Rendimento **baixo a médio**\n'
                '• GPUs possuem **vida útil**'
            ),
            inline=False
        )

        # ===============================
        # Mineração ASIC
        # ===============================
        embed.add_field(
            name='⛏️ Mineração com ASICs',
            value=(
                '`?asics` → Ver ASICs disponíveis\n'
                '`?comprarasic <modelo>` → Comprar ASIC\n\n'
                '**Modelos disponíveis:**\n'
                '• **Antminer S9** — Barato, lucro baixo\n'
                '• **Antminer S17** — Intermediário\n'
                '• **Antminer S19** — **R$10.000**, lucro alto\n\n'
                '• ASICs rendem **muito mais que GPUs**\n'
                '• Consomem mais energia (simulado)'
            ),
            inline=False
        )

        # ===============================
        # ASIC Farm
        # ===============================
        embed.add_field(
            name='🏭 ASIC Farm',
            value=(
                '`?asicfarm` → Comprar ASIC Farm completa\n\n'
                '• Custo: **R$250.000**\n'
                '• Rendimento: **≈ R$4.300 por minuto em BTC**\n'
                '• Baseado em regra de três dos ASICs\n'
                '• Topo da mineração 💎'
            ),
            inline=False
        )

        # ===============================
        # Bitcoin
        # ===============================
        embed.add_field(
            name='₿ Bitcoin',
            value=(
                '`?btc` → Ver saldo em BTC\n'
                '`?venderbtc <quantidade>` → Converter BTC em reais\n\n'
                '• **1 BTC = R$ 400.000**'
            ),
            inline=False
        )

        # ===============================
        # Bens / Garagem
        # ===============================
        embed.add_field(
            name='🚗 Garagem & Bens',
            value=(
                '`?garagem` → Ver tudo que você possui\n\n'
                '• GPUs\n'
                '• ASICs\n'
                '• ASIC Farm\n'
                '• Carros\n'
                '• Mansões'
            ),
            inline=False
        )

        # ===============================
        # Atividades Ilegais (RP)
        # ===============================
        embed.add_field(
            name='🚨 Atividades Ilegais (RP)',
            value=(
                '`?cc` → Golpe de cartão\n'
                '• Ganho: **R$200 a R$20.000**\n'
                '• **10% chance de prisão**\n\n'
                '`?trafico` → Tráfico\n'
                '• Ganho alto\n'
                '• **25% chance de prisão**\n\n'
                '⚠️ **3 prisões = dinheiro confiscado**'
            ),
            inline=False
        )

        # ===============================
        # Social
        # ===============================
        embed.add_field(
            name='👤 Social',
            value=(
                '`?perfil [@usuário]` → Perfil econômico\n'
                '`?ranking` → Top 10 mais ricos'
            ),
            inline=False
        )

        embed.set_footer(
            text='💡 Dica: ASICs e Farms são o caminho mais rápido para ficar milionário.'
        )

        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Ajuda(bot))
