# TrackerBot

A Telegram bot that watches for new releases and tags, and posts a message when one appears.

It tracks:

- **AOSP**: new security and platform tags, and new release branches
- **Chromium**: new Android Stable versions
- **GitHub** and **GitLab**: new tags in the repos you list
- **Any git repo**: new tags, found with `git ls-remote`

## Running

With Docker, copy `docker-compose.yml`, fill in your values and run:

```sh
docker compose up -d
```

Without Docker:

```sh
pip install -r requirements.txt
python main.py
```

Settings are read from environment variables or a `.env` file.

## Configuration

| Variable | Description |
|---|---|
| `BOT_TOKEN` | Telegram bot token from @BotFather |
| `CHAT_ID` | Chats to post to, comma-separated |
| `GITHUB_REPOS` | GitHub repos to track, e.g. `owner/repo,owner/other` |
| `GITHUB_TOKEN` | Optional. Raises GitHub's limit of 60 requests an hour |
| `GITLAB_REPOS` | GitLab repos to track, e.g. `group/project` |
| `GITLAB_TOKEN` | Optional GitLab access token |
| `GENERIC_GIT_REPOS` | Git repo URLs to track |
| `CHECK_INTERVAL` | Seconds between checks. If unset, the bot checks once and exits |

To post from your own Telegram account instead of a bot, set `TG_USER_ENABLED=true`, along with `TG_API_ID` and `TG_API_HASH` from https://my.telegram.org/apps and `TG_USER_TARGETS` for the chats to post to. Run `python list_chats.py` to find chat IDs. Messages sent this way have a text link instead of a button.

## Saved tags

Tags already reported are stored in `data/saved_tags.txt`, so each one is sent only once. When you add a GitHub repo, its existing tags are saved without sending anything; only tags created after that are reported.

To send a tag again, delete its line from the file and restart the bot.
