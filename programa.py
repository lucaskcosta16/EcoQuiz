import discord
from discord.ext import commands 

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Fizemos login como {bot.user}')
    print(f'Digite $iniciar se tiver alguma duvida')

@bot.command()
async def iniciar(ctx):
    await ctx.send('Seja bem-vindo ao EcoQuiz!!! O quiz perfeito para começar a ententer e combater a poluição.')
    await ctx.send('Digite $quiz para iniciar o quiz')
    

@bot.command()
async def quiz(ctx):
    await ctx.send('Questão 1: O que devemos fazer com o nosso lixo')
    await ctx.send('A) Jogar em qualquer lugar')
    await ctx.send('B) Jogar no lixo')
    await ctx.send('C) Queimar o lixo')
    await ctx.send('D) Enterrar o lixo')
    await ctx.send('Digite, em letra maiuscula, a letra que voce escolher')
    def check(m):
        return m.author == ctx.author and m.content.upper() in ["A", "B", "C", "D"]
    msg = await bot.wait_for("message", check=check)

    resposta = str(msg.content)
    
    if resposta == "B":
        await ctx.send('Voce acertou!!!')
    else:
        await ctx.send('Voce errou...')
    await ctx.send('Devemos jogar lixo no lixo para evitar poluição, proteger a saúde, prevenir enchentes e ajudar na reciclagem.')
    await ctx.send('Todos os materiais citados podem ser reciclados.')
    await ctx.send('Questão 2: Para ajudar na reciclagem, devemos Separar os lixos em vidro, papel, metal, plástico e orgânico')
    await ctx.send('A) Verdadeiro')
    await ctx.send('B) Falso')
    await ctx.send('Digite, em letra maiuscula, a letra que voce escolher')
    msg2 = await bot.wait_for("message", check=check)

    resposta2 = str(msg2.content)
    
    if resposta2 == "A":
        await ctx.send('Voce acertou!!!')
    else:
        await ctx.send('Voce errou...')
    await ctx.send('A separação de lixos ajuda na reciclagem pois isso facilita o reaproveitamento dos materiais.')
    await ctx.send('Questão 3: Quais desses materiais são recicláveis')
    await ctx.send('A) Plástico')
    await ctx.send('B) Vidro')
    await ctx.send('C) Papel')
    await ctx.send('D) Todas as alternativas')
    await ctx.send('Digite, em letra maiuscula, a letra que voce escolher')
    msg3 = await bot.wait_for("message", check=check)

    resposta3 = str(msg3.content)
    
    if resposta3 == "D":
        await ctx.send('Voce acertou!!!')
    else:
        await ctx.send('Voce errou...')
    await ctx.send('Todos os materiais citados podem ser reciclados.')
    await ctx.send('Fim do quiz')


@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    await bot.process_commands(message)

bot.run("T")
