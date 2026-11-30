# Purdue Vegetarian Dining Discord Bot

A Discord bot that fetches and filters the vegetarian menu options for Purdue University's residential dining courts.

## The Problem
As a vegetarian, checking the options across Purdue's dining courts on the official app or website is repetitive, especially because you have to click through each dining court and station individually before every meal. I wanted a quick way to check all vegetarian options right from Discord.

## How It Works
A user types `!breakfast [dining court]`, `!lunch [dining court]`, or `!dinner [dining court]` (for example, `!lunch` or `!lunch wiley`), or `!help` to see all commands. Commands are case-insensitive.

- If a dining court is specified, the bot validates the name and sends an HTTP GET request to the Purdue HFS Dining API for today's date (in Purdue's local timezone).
- If no dining court is specified, it loops through all 5 residential dining courts (`Earhart`, `Ford`, `Hillenbrand`, `Wiley`, `Windsor`) and sends a separate embed for each.
- For each court, it checks if the court is open, filters for items where `IsVegetarian` is `true`, skips stations with no vegetarian options, and replies with a formatted Discord embed.
- Invalid locations, closed dining courts, and API/network errors are handled with clean error embeds instead of crashing.

![System Diagram](System_Diagram.png)

## Tech Stack
- **Language:** Python
- **Libraries:**
  - `discord.py`: handles Discord bot connection, commands, and embeds
  - `requests`: sends HTTP GET requests to the dining API
  - `datetime` & `zoneinfo` (built-in): gets today's date in `America/Indiana/Indianapolis`
  - `tzdata`: provides IANA timezone data so `zoneinfo` also works on Windows machines
  - `python-dotenv`: loads the Discord bot token from `.env`
- **Data Storage:** In-memory. The bot fetches the menu on each command and parses the JSON in memory.
- **External Data Source:** Purdue HFS Dining Menus v2 API (returns JSON, no API key needed).
- **Other Tools:** Git/GitHub, `venv`, `.env`, and `.gitignore` to keep the bot token out of the repo.

## Setup & Usage

### Prerequisites
- Python 3.9+
- A Discord account and a server where you have permission to add bots

### Discord Bot Setup
1. Go to the [Discord Developer Portal](https://discord.com/developers/applications) and click **New Application**.
2. Open the **Bot** tab, enable **Message Content Intent**, and click **Reset Token** to copy your bot token.
3. Open **OAuth2**, then click **URL Generator**, check the `bot` scope, and select **Send Messages** and **Embed Links** under Bot Permissions.
4. Open the generated URL in your browser to invite the bot to your Discord server.

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Taran-Singh27/purdue-veg-dining-bot.git
   cd purdue-veg-dining-bot
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv          # use python on Windows
   source venv/bin/activate      # macOS / Linux / WSL
   # venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the root folder and add your bot token:
   ```env
   DISCORD_TOKEN=your_discord_bot_token_here
   ```

5. Run the bot:
   ```bash
   python3 bot.py              # use python on Windows
   ```

### Commands
- `!breakfast [location]` — Today's vegetarian breakfast menu
- `!lunch [location]` — Today's vegetarian lunch menu
- `!dinner [location]` — Today's vegetarian dinner menu
- `!help` — Lists available commands and dining courts

### Example Usage
**Input:**
```text
!lunch wiley
```

**Output:**

![Example Output for !lunch wiley](Example_Output.png)

## Demo
[Demo Video](https://www.youtube.com/watch?v=84CnSyBPCTM)

## Roadmap
- [x] Fetch and filter vegetarian menu items from the Purdue HFS Dining API (`menu.py`).
- [x] Build Discord commands (`!breakfast`, `!lunch`, `!dinner`, `!help`) with formatted embeds (`bot.py`).
- [x] Support checking all 5 residential dining courts at once when no location is given.
- [x] Add case-insensitive commands, location validation, Purdue timezone handling, and error handling for closed courts, missing tokens, and API/network failures.
- [ ] Send an automated daily alert when favorite vegetarian foods show up.
- [ ] Add extra filters for vegan items or specific allergens.
- [ ] Add a command to show nutrition for specific dishes.

## Author
Taran Singh ([Taran-Singh27](https://github.com/Taran-Singh27))
