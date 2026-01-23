import discord
from discord.ext import commands
from database import get_user_data, update_user_data
from config import GPUS

class Comprar(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name='comprar')
    async def comprar(self, ctx, *, gpu_nome: str):
        """Compra uma GPU para mineração"""
        user_data = get_user_data(ctx.author.id)
        
        # Normaliza o nome da GPU
        gpu_nome = gpu_nome.upper().replace('  ', ' ')
        gpu_encontrada = None
        
        for nome in GPUS.keys():
            if nome.upper() == gpu_nome:
                gpu_encontrada = nome
                break
        
        if not gpu_encontrada:
            await ctx.send('❌ GPU não encontrada! Use `!loja` para ver as GPUs disponíveis.')
            return
        
        gpu_info = GPUS[gpu_encontrada]
        
        if user_data['reais'] < gpu_info['preco']:
            await ctx.send(f'❌ Saldo insuficiente! Você precisa de **R$ {gpu_info["preco"]:.2f}**, mas tem apenas **R$ {user_data["reais"]:.2f}**')
            return
        
        user_data['reais'] -= gpu_info['preco']
        user_data['gpus'].append({
            'nome': gpu_encontrada,
            'vida_restante': gpu_info['vida_util'],
            'minerando_desde': None
        })
        update_user_data(ctx.author.id, user_data)
        
        embed = discord.Embed(
            title='✅ Compra Realizada!',
            description=f'Você comprou uma **{gpu_encontrada}**!',
            color=discord.Color.green()
        )
        embed.add_field(name='💰 Saldo Restante', value=f'R$ {user_data["reais"]:.2f}', inline=True)
        embed.add_field(name='🎮 Total de GPUs', value=len(user_data['gpus']), inline=True)
        embed.set_footer(text='Use !minerar para começar a minerar!')
        
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Comprar(bot))