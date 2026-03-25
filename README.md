# Codie-Bot

Codie-Bot is a demonstration Discord bot for a coding club.
This project is designed to teach Discord bot development while practicing core Python skills.

## Learning goals

By the end of this project, students should be able to:
- Run a Python project with external packages
- Use environment variables for secrets
- Understand event-driven programming
- Write asynchronous Python functions with `async` and `await`
- Build and test simple Discord bot commands

## Python knowledge needed

Students should know these Python basics before starting:
- Variables and strings
- Functions and function parameters
- `if` statements
- Basic imports (`import ...`)

Students will learn these Python topics during the lesson:
- Async functions (`async def`)
- Awaiting async calls (`await`)
- Decorators (such as `@bot.command`)
- Error handling basics with command permissions

## Project files

- `main.py` - Bot code (events, commands, permissions)
- `requirements.txt` - Python dependencies
- `.env` (you create this) - Bot token storage

## Setup guide

### 1) Create a Discord bot application

1. Open the Discord Developer Portal.
2. Create a new application.
3. Create a bot inside that application.
4. Copy the bot token (keep it private).

### 2) Invite the bot to your server

In the Developer Portal:
- Enable `MESSAGE CONTENT INTENT` and `SERVER MEMBERS INTENT`
- Generate an invite URL with bot permissions to read/send messages and manage roles

### 3) Install Python dependencies

Run in the project folder:

```bash
pip install -r requirements.txt
```

### 4) Create a `.env` file

Create a `.env` file in the project root:

```env
DISCORD_TOKEN=your_bot_token_here
```

### 5) Run the bot

```bash
python main.py
```

If setup is correct, the terminal will print that the bot is ready.

## Teaching walkthrough (code-along)

Recommended classroom sequence:
1. Explain imports and why `discord.py` is needed.
2. Explain intents and what data the bot is allowed to read.
3. Run the `on_ready` event.
4. Add and test a basic command (`!hello`).
5. Add role commands (`!assign`, `!remove`) and discuss permissions.
6. Test `!streamer` and show role-protected commands.
7. Show `on_message` moderation example and explain safe community rules.

## Available commands

- `!hello` - Basic command example
- `!assign` - Gives the Streamer role (if it exists)
- `!remove` - Removes the Streamer role
- `!member` - Role-protected command
- `!dm <message>` - Sends a direct message to the user
- `!reply` - Demonstrates reply behavior
- `!poll <question>` - Creates a one-hour poll

## Practice exercises for students

1. Change the greeting text in `!hello`.
2. Create a `!rules` command that posts server rules.
3. Add a `!helpclub` command that explains available commands.
4. Modify the poll answers for your own classroom use.
5. Add one command with input validation.

## Common troubleshooting

- Bot is online but ignores commands:
	- Check prefix is `!`
	- Confirm message content intent is enabled
- Bot fails to start:
	- Check `.env` exists and `DISCORD_TOKEN` is correct
- Role commands fail:
	- Make sure a role named `Streamer` exists
	- Make sure the bot has permission to manage roles

## Safety and good habits

- Never share your bot token
- Keep secrets in `.env`, never in source code
- Test in a private server before using in a larger community

## Next lesson ideas

- Split commands into cogs
- Add logging for command usage
- Save data with a lightweight database
