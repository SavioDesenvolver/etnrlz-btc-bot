import discord
from discord.ext import commands
import asyncio
import os
from config import TOKEN, COMMAND_PREFIX
from database import init_database, periodic_save
from utils import mining_loop

# Configurações
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=COMMAND_PREFIX, intents=intents)

@bot.event
async def on_ready():
    print(f'🤖 Bot conectado como {bot.user}')
    print(f'📊 Servidor(es): {len(bot.guilds)}')
    print(f'👥 Usuários: {len(bot.users)}')
    
    # Inicia o loop de mineração
    bot.loop.create_task(mining_loop(bot))
    
    # Inicia o loop de salvamento periódico (a cada 60 segundos)
    bot.loop.create_task(auto_save())

async def auto_save():
    """Loop de salvamento automático do database"""
    while True:
        await asyncio.sleep(60)
        periodic_save()

async def load_commands():
    """Carrega todos os comandos da pasta cmd"""
    for filename in os.listdir('./cmd'):
        if filename.endswith('.py') and filename != '__init__.py':
            try:
                await bot.load_extension(f'cmd.{filename[:-3]}')
                print(f'✅ Comando carregado: {filename[:-3]}')
            except Exception as e:
                print(f'❌ Erro ao carregar {filename}: {e}')

async def main():
    """Função principal"""
    init_database()
    async with bot:
        await load_commands()
        await bot.start(TOKEN)

if __name__ == '__main__':
    asyncio.run(main())

