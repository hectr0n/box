import discord
import random

start = 8
characters = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","1","2","3","4","5","6","7","8","9","0","!","@","#","$","%","&","*"]

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# ================= READY =================
@client.event
async def on_ready():
    print("Bot ligado como", client.user)

# ================= MESSAGE =================
@client.event
async def on_message(message):
    if message.author == client.user:
        return

    msg = message.content.lower()

    if msg == "oi":
        await message.channel.send("Olá!")
        return

    elif msg == "eu te adoro box":
        await message.channel.send("Fico muito feliz com isso 😄")
        return

    elif msg == "qual sua data de criação":
        await message.channel.send("20/01/2026")
        return

    elif msg == "que grupo é esse":
        await message.channel.send("É Os guri")
        return

    elif msg == "em que ano estamos":
        await message.channel.send("2026")
        return
    
    elif msg == "meme":
        await message.channel.send("Opa pão?🙂🍞👍")
        return

    elif msg == "thau":
        await message.channel.send("🙂")
        return
    elif msg == "me gere uma senha":
        senha = []
        for i in range(start):
            char = random.choice(characters)
            senha.append(char)
        await message.channel.send(senha)
        return
client.run()
