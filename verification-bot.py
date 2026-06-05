import discord
import random

# --- CONFIGURATION ---
VERIFIED_ROLE_ID = 1512495369530118314 
CHANNEL_ID = 1512505489320050959 

# Paste your private bot token inside the quotes below:
BOT_TOKEN = "PASTE_YOUR_SECRET_TOKEN_HERE"


# --- BOT SETUP ---
intents = discord.Intents.default()
client = discord.Client(intents=intents)

# --- THE POP-UP BOX ---
class VerificationModal(discord.ui.Modal, title="Human Verification"):
    def __init__(self, num1, num2):
        super().__init__()
        self.num1 = num1
        self.num2 = num2
        self.correct_answer = num1 + num2

        self.answer_input = discord.ui.TextInput(
            label=f"What is {num1} + {num2}?",
            placeholder="Type your answer here...",
            required=True,
            max_length=3
        )
        self.add_item(self.answer_input)

    async def on_submit(self, interaction: discord.Interaction):
        try:
            user_answer = int(self.answer_input.value.strip())
        except ValueError:
            await interaction.response.send_message("❌ Invalid number. Please try again!", ephemeral=True)
            return

        if user_answer == self.correct_answer:
            role = interaction.guild.get_role(VERIFIED_ROLE_ID)
            if role:
                await interaction.user.add_roles(role)
                await interaction.response.send_message("✅ Verification successful! Welcome to the server.", ephemeral=True)
            else:
                await interaction.response.send_message("❌ Error: Verified role not found. Check your role ID!", ephemeral=True)
        else:
            await interaction.response.send_message("❌ Incorrect answer. Click the button to try again!", ephemeral=True)

# --- THE BUTTON PANEL ---
class VerificationView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None) 

    @discord.ui.button(label="Verify Here", style=discord.ButtonStyle.green, custom_id="verify_button")
    async def verify_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        num1 = random.randint(1, 9)
        num2 = random.randint(1, 9)
        await interaction.response.send_modal(VerificationModal(num1, num2))

# --- AUTOMATIC PANEL DEPLOYMENT ---
@client.event
async def on_ready():
    client.add_view(VerificationView())
    print(f"Logged in successfully as {client.user.name}!")
    
    channel = client.get_channel(CHANNEL_ID)
    if channel:
        async for message in channel.history(limit=10):
            if message.author == client.user:
                print("Verification panel is already active in your channel!")
                return
                
        embed = discord.Embed(
            title="🔒 Server Verification",
            description="To access the rest of the server, click the green button below and solve the quick math problem!",
            color=discord.Color.blue()
        )
        await channel.send(embed=embed, view=VerificationView())
        print("🚀 Panel successfully sent to your channel automatically!")
    else:
        print("❌ Error: Could not find the channel. Make sure your CHANNEL_ID is correct!")

# --- START THE BOT ---
client.run(BOT_TOKEN)
