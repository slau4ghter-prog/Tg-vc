import asyncio
from pyrogram import Client, idle
from pytgcalls import PyTgCalls
from pytgcalls.types.input_stream import AudioPiped

api_id = 37196269
api_hash = "3e8f0045b008fbf182d404189298d8ed"

app = Client("user", api_id=api_id, api_hash=api_hash)
call = PyTgCalls(app)

GROUP_ID = -1003471960881

@app.on_message()
async def handler(client, message):
    if message.text == ".play":
        await call.join_group_call(
            GROUP_ID,
            AudioPiped("song.mp3")
        )
        await message.reply("🎵 Playing!")

async def main():
    await app.start()
    await call.start()
    print("Userbot Started")
    await idle()

asyncio.run(main())