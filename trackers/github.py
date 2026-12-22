import requests
import logging
from typing import List, Optional, Set, Tuple
from .base import BaseTracker
from config import GITHUB_REPOS, GITHUB_TOKEN, GITHUB_API_URL
from utils import format_update

logger = logging.getLogger("trackerbot.trackers.github")

class GitHubTracker(BaseTracker):
    def __init__(self):
        super().__init__("GitHub")
        self.repos = [r.strip() for r in GITHUB_REPOS.split(",") if r.strip()]

    def _fetch_all_tags(self, repo: str, headers: dict) -> List[str]:
        tags = []
        url = f"{GITHUB_API_URL}/{repo}/tags?per_page=100"
        while url:
            response = requests.get(url, headers=headers, timeout=30)
            response.raise_for_status()
            tags.extend(t["name"] for t in response.json())
            url = response.links.get("next", {}).get("url")
        return tags

    async def fetch_new_updates(self, saved_tags: Set[str]) -> List[Tuple[str, Optional[str]]]:
        if not self.repos:
            return []

        updates = []
        headers = {"Accept": "application/vnd.github.v3+json"}
        if GITHUB_TOKEN:
            headers["Authorization"] = f"token {GITHUB_TOKEN}"

        for repo in self.repos:
            try:
                tags = self._fetch_all_tags(repo, headers)
                # First time this repo is checked: save existing tags without notifying
                seeded_key = f"GITHUB_SEEDED:{repo}"
                first_run = seeded_key not in saved_tags
                if first_run:
                    updates.append((seeded_key, None))

                # GitHub lists tags by name, not date, so compare all of them
                for tag in reversed(tags):
                    key = f"GITHUB:{repo}:{tag}"
                    if key in saved_tags:
                        continue
                    if first_run:
                        updates.append((key, None))
                        continue
                    repo_url = f"https://github.com/{repo}/releases/tag/{tag}"
                    message = format_update("🐙", "New GitHub tag", tag, repo_url, "View on GitHub", repo=repo)
                    updates.append((key, message))
            except Exception as e:
                logger.error(f"Failed to fetch GitHub tags for {repo}: {e}")

        return updates
