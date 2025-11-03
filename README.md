# Simple Telegram Bot with Groq Integration

This is a simple Telegram bot that uses the Groq API to answer questions.

## Prerequisites

- Python 3.13+
- A Telegram Bot Token
- A Groq API Key

## Getting a Telegram Bot Token

Open Telegram:

On your phone → open the Telegram app.

On your computer → open Telegram Desktop.

Or, in your browser, go to https://web.telegram.org/

Find BotFather:

In the Telegram search bar, type @BotFather.

The correct one has a blue checkmark (official account).

Start the chat:

Click Start (or send /start).

Create a new bot:

Send /newbot.

BotFather will ask for:

A name (display name shown to users).

A username (must end with bot, e.g., xxxx_bot).

Get your token:

BotFather will reply with a message of your token.

## Setup

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create a Conda environment:**

    ```bash
    conda env create -f environment.yml
    conda activate tg_simple
    ```

3.  **Create a `.env` file:**

    Create a file named `.env` in the root of the project and add your API keys:

    ```
    TELEGRAM_BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"
    GROQ_API_KEY="YOUR_GROQ_API_KEY"
    ```

4.  **Run the bot:**

    ```bash
    python simple_tg.py
    ```

## Usage

- Start a chat with your bot on Telegram.
- Send the `/start` command.
- Send any message to the bot, and it will respond with an answer from the Groq API.
