"""Telegram bot with AI-powered responses."""
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)
from telegram.constants import ChatAction
import config
from openrouter_client import OpenRouterClient
from query_classifier import QueryClassifier, QueryType

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Initialize OpenRouter client and query classifier
ai_client = OpenRouterClient()
classifier = QueryClassifier()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /start command."""
    if not update.message:
        return
    
    welcome_message = (
        "👋 Привет! Я AI-бот с умным выбором моделей.\n\n"
        "Ты можешь:\n"
        "• Добавить меня в групповые чаты\n"
        "• Упомянуть меня (@{}) или ответить на мои сообщения\n"
        "• Писать мне в личку\n\n"
        "Я автоматически выбираю лучшую AI-модель для твоего запроса:\n"
        "🔍 Perplexity - для поиска информации\n"
        "🧠 Claude - для сложных задач\n"
        "💬 Gemini - для обычного общения\n\n"
        "Используй /help для подробной информации!"
    ).format(context.bot.username)
    
    await update.message.reply_text(welcome_message)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /help command."""
    if not update.message:
        return
    
    help_text = (
        "🤖 *Как использовать бота:*\n\n"
        "*В личных сообщениях:*\n"
        "Просто напиши мне любое сообщение!\n\n"
        "*В групповых чатах:*\n"
        "• Упомяни меня: @{} твой вопрос\n"
        "• Ответь на моё сообщение\n\n"
        "*Команды:*\n"
        "/start - Запустить бота\n"
        "/help - Показать эту справку\n"
        "/clear - Очистить историю диалога\n\n"
        "💡 Бот помнит последние 3 твоих сообщения и 3 своих ответа.\n"
    ).format(context.bot.username)
    
    await update.message.reply_text(help_text, parse_mode='Markdown')


async def clear_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /clear command - clear conversation history."""
    if not update.message:
        return
    
    # Clear conversation history
    context.chat_data["conversation_history"] = []
    
    await update.message.reply_text(
        "🗑️ История диалога очищена. Начнем с чистого листа!"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle incoming messages."""
    if not update.message or not update.message.text:
        return
    
    message = update.message
    chat_type = message.chat.type
    bot_username = context.bot.username
    chat_id = message.chat_id
    
    # Initialize conversation history for this chat
    if "conversation_history" not in context.chat_data:
        context.chat_data["conversation_history"] = []
    
    # Determine if bot should respond
    should_respond = False
    user_message = message.text
    
    if chat_type == "private":
        # Always respond in private chats
        should_respond = True
    else:
        # In group chats, respond only if:
        # 1. Bot is mentioned
        # 2. Message is a reply to bot's message
        
        # Check if bot is mentioned
        if message.entities:
            for entity in message.entities:
                if entity.type == "mention":
                    mention_text = user_message[entity.offset:entity.offset + entity.length]
                    if mention_text == f"@{bot_username}":
                        should_respond = True
                        # Remove the mention from the message
                        user_message = user_message.replace(f"@{bot_username}", "").strip()
                        break
        
        # Check if message is a reply to bot
        if message.reply_to_message and message.reply_to_message.from_user.id == context.bot.id:
            should_respond = True
    
    if not should_respond:
        return
    
    # Don't respond to empty messages
    if not user_message.strip():
        return
    
    try:
        # Send typing action
        await context.bot.send_chat_action(chat_id=message.chat_id, action=ChatAction.TYPING)
        
        # Classify query type using AI
        query_type = await classifier.classify_with_ai(user_message)
        
        # Map query type to model name for logging
        model_names = {
            QueryType.SEARCH: "Perplexity (web search)",
            QueryType.COMPLEX: "Claude Sonnet 4.5 (complex tasks)",
            QueryType.CASUAL: "Gemini 2.5 Flash (casual chat)"
        }
        
        # Get conversation history (last 6 messages: 3 from user, 3 from bot)
        conversation_history = context.chat_data.get("conversation_history", [])
        
        # Generate AI response with appropriate model
        logger.info(f"Query type: {query_type.value} → Using {model_names[query_type]}")
        logger.info(f"Message: {user_message[:50]}...")
        response, usage_info = await ai_client.generate_response(
            user_message, 
            query_type=query_type,
            conversation_history=conversation_history
        )
        
        # Format cost information in rubles
        cost_usd = usage_info['cost']
        cost_rub = cost_usd * config.USD_TO_RUB_RATE
        
        # Format with appropriate precision
        if cost_rub >= 0.01:
            cost_str = f"{cost_rub:.2f}₽"
        elif cost_rub >= 0.001:
            cost_str = f"{cost_rub:.3f}₽"
        else:
            cost_str = f"{cost_rub:.4f}₽"
        
        # Add model and cost info to response
        footer = f"\n\n💡 {usage_info['model_name']} | {cost_str}"
        full_response = response + footer
        
        # Send response with Markdown formatting
        try:
            await message.reply_text(full_response, parse_mode='Markdown')
        except Exception as e:
            # If Markdown parsing fails, try without formatting
            logger.warning(f"Markdown parsing failed: {e}, sending without formatting")
            await message.reply_text(full_response)
        logger.info(f"Response sent | Tokens: {usage_info['input_tokens']}→{usage_info['output_tokens']} | Cost: {cost_str} (${cost_usd:.6f})")
        logger.info("Response sent successfully")
        
        # Update conversation history (keep last 6 messages: 3 pairs of user-assistant)
        conversation_history.append({"role": "user", "content": user_message})
        conversation_history.append({"role": "assistant", "content": response})
        
        # Keep only last 6 messages (3 from user + 3 from assistant)
        if len(conversation_history) > 6:
            conversation_history = conversation_history[-6:]
        
        context.chat_data["conversation_history"] = conversation_history
    
    except Exception as e:
        logger.error(f"Error handling message: {str(e)}")
        error_message = "Sorry, I encountered an error while processing your request. Please try again later."
        await message.reply_text(error_message)


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle errors."""
    logger.error(f"Update {update} caused error {context.error}")


def main() -> None:
    """Start the bot."""
    logger.info("Starting bot...")
    
    # Create application
    application = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()
    
    # Register handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("clear", clear_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Register error handler
    application.add_error_handler(error_handler)
    
    # Start the bot
    logger.info("Bot started successfully! Press Ctrl+C to stop.")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()

