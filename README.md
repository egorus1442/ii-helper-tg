# Telegram AI Bot

A Telegram bot that can be added to group chats and responds to mentions using AI-powered responses via OpenRouter (Gemini 2.5 Flash).

## Features

- ✅ Works in private chats and group chats
- ✅ Responds when mentioned in groups (`@botname`)
- ✅ Responds to replies to bot's messages
- ✅ AI-powered responses using Gemini 2.5 Flash via OpenRouter
- ✅ Simple and clean code structure

## Prerequisites

- Python 3.8 or higher
- Telegram Bot Token (from [@BotFather](https://t.me/BotFather))
- OpenRouter API Key (from [https://openrouter.ai/](https://openrouter.ai/))

## Setup Instructions

### 1. Create a Telegram Bot

1. Open Telegram and search for [@BotFather](https://t.me/BotFather)
2. Send `/newbot` command
3. Follow the instructions to create your bot
4. Copy the bot token provided by BotFather

### 2. Get OpenRouter API Key

1. Go to [https://openrouter.ai/](https://openrouter.ai/)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key and copy it

### 3. Install Dependencies

```bash
# Create a virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### 4. Configure Environment Variables

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` file and add your credentials:
```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_SITE_URL=https://yourdomain.com  # Optional
OPENROUTER_SITE_NAME=YourBotName  # Optional
```

### 5. Run the Bot

```bash
python bot.py
```

You should see:
```
Bot started successfully! Press Ctrl+C to stop.
```

## Usage

### In Private Chats

Simply send any message to the bot, and it will respond using AI.

### In Group Chats

1. Add the bot to your group chat
2. Mention the bot: `@yourbotname What is the weather today?`
3. Or reply to any of the bot's messages

The bot will respond with AI-generated answers.

## Commands

- `/start` - Start the bot and see welcome message
- `/help` - Show help information

## Project Structure

```
bot-helper/
├── bot.py                 # Main bot logic
├── openrouter_client.py   # OpenRouter API client
├── config.py              # Configuration and environment variables
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment file
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## Configuration

### Smart Model Routing

The bot automatically selects the best AI model based on query type:

- **Perplexity Sonar Pro** - Web search and factual information
- **Claude Sonnet 4.5** - Complex tasks and applied skills  
- **Gemini 2.5 Flash Lite** - Casual chat with friends

Each response includes model name and cost information in rubles (90₽/$):
```
💡 Gemini 2.5 Flash Lite | 0.0011₽
```

You can change the currency rate in `config.py` by updating `USD_TO_RUB_RATE`.

You can customize models in `config.py`. See [OpenRouter Models](https://openrouter.ai/models) for available options.

## Troubleshooting

### Bot doesn't respond in groups

Make sure:
1. Bot has permission to read messages in the group
2. You're mentioning the bot correctly with `@botname`
3. Or replying to bot's messages

### API Errors

Check:
1. Your OpenRouter API key is valid
2. You have credits/quota available on OpenRouter
3. Network connection is stable

### Environment Variable Errors

Ensure:
1. `.env` file exists in the project root
2. All required variables are set
3. No extra spaces around `=` in `.env` file

## Development

To modify the bot behavior:

- **Message handling**: Edit `handle_message()` in `bot.py`
- **AI responses**: Modify `generate_response()` in `openrouter_client.py`
- **Configuration**: Update `config.py`

## Security Notes

- Never commit `.env` file to version control
- Keep your API keys secure
- Use environment variables for all sensitive data

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review OpenRouter documentation
3. Check Telegram Bot API documentation

## Credits

- Built with [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot)
- AI powered by [OpenRouter](https://openrouter.ai/)
- Uses Google's Gemini 2.5 Flash model

