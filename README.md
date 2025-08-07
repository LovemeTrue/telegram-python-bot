## Welcome to the PrayerUnion Telegram bot.

The Telegram bot is designed to connect and unite people into prayer groups.

In the future, the bot will provide a link to a Telegram channel for users to communicate and connect.

The bot will also provide a link to the official ministry resource.

Command descriptions:

* `/hello_world` - test command

* `/registration` - starts the user registration process, requests their data, and enters it into the database.

* `/help` - displays information about available bot commands.

* `/history` - displays the history of recorded logs (loguru) for a specific date, for example: /history 2024.09.24

* `/churches_map` - this command is a handler for the "Map of the Body of Christ" button

Button descriptions:

* `"Map of the Body of Christ"` - this button parses the database, finds existing church addresses in the database, and generates a link to Yandex Maps; it also works with the Yandex Maps API in a test format.

* `"Donate"` - currently, this button sends the ministry partners' website to the chat. In the future, this button will connect to the bank API.# telegram-python-bot