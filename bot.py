from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackContext

TOKEN = "8516339596:AAEShp-BK7qIX5G5dITfgSFeJgCUubZ-A-Y"

# Public Domain Movies Database
movies = {
    "night of the living dead": {
        "poster": "https://upload.wikimedia.org/wikipedia/commons/6/63/Night_of_the_Living_Dead_poster.jpg",
        "link": "https://archive.org/details/night_of_the_living_dead"
    },
    "the gold rush": {
        "poster": "https://upload.wikimedia.org/wikipedia/commons/7/7e/The_Gold_Rush_1925_Poster.jpg",
        "link": "https://archive.org/details/TheGoldRush1925"
    },
    "his girl friday": {
        "poster": "https://upload.wikimedia.org/wikipedia/commons/7/75/His_Girl_Friday_poster.jpg",
        "link": "https://archive.org/details/his_girl_friday"
    }
}

def start(update: Update, context: CallbackContext):
    update.message.reply_text(
        "🎬 Welcome to Smart Movie Bot\n\n"
        "Search movie like this:\n"
        "/movie movie_name"
    )

def movie(update: Update, context: CallbackContext):
    if len(context.args) == 0:
        update.message.reply_text("Please type movie name.\nExample:\n/movie The Gold Rush")
        return

    movie_name = " ".join(context.args).lower()

    if movie_name in movies:
        data = movies[movie_name]

        keyboard = [
            [InlineKeyboardButton("🎬 Watch Free (Legal)", url=data["link"])],
            [InlineKeyboardButton("🔎 Search on Plex", url=f"https://watch.plex.tv/search?q={movie_name.replace(' ', '%20')}")]
        ]

        reply_markup = InlineKeyboardMarkup(keyboard)

        update.message.reply_photo(
            photo=data["poster"],
            caption=f"🎬 {movie_name.title()}\n\nAvailable Free (Public Domain)",
            reply_markup=reply_markup
        )
    else:
        plex_link = f"https://watch.plex.tv/search?q={movie_name.replace(' ', '%20')}"

        keyboard = [
            [InlineKeyboardButton("🔎 Search on Plex", url=plex_link)],
            [InlineKeyboardButton("🎥 Free Movies Section", url="https://watch.plex.tv/free")]
        ]

        reply_markup = InlineKeyboardMarkup(keyboard)

        update.message.reply_text(
            f"Movie not found in free database.\n\nSearch here:",
            reply_markup=reply_markup
        )

def main():
    updater = Updater(TOKEN)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("movie", movie))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
