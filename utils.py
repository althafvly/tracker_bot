import html
import os
from dataclasses import dataclass
import logging
from packaging import version as pkg_version
from config import SAVED_TAGS_FILE

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("trackerbot")

def safe_version_parse(tag: str):
    """Try to parse as semantic version, otherwise return the raw tag for fallback sorting."""
    tag_clean = tag.lstrip('v')
    try:
        return pkg_version.parse(tag_clean)
    except Exception:
        # fallback: ensure non-semver tags still sort consistently
        return pkg_version.parse("0")  # put unknowns at the bottom

def load_saved_tags() -> set[str]:
    if not os.path.exists(SAVED_TAGS_FILE):
        return set()
    with open(SAVED_TAGS_FILE, "r") as f:
        return set(line.strip() for line in f.readlines())

def save_tags(tags: set[str]):
    with open(SAVED_TAGS_FILE, "w") as f:
        for tag in sorted(tags):
            f.write(tag + "\n")

@dataclass
class Notification:
    """A notification message with a link, shown as a button where Telegram allows it."""
    text: str
    url: str
    link_text: str

    def with_link(self) -> str:
        return f'{self.text}\n\n🔗 <a href="{html.escape(self.url, quote=True)}">{html.escape(self.link_text)}</a>'


def format_update(icon: str, title: str, ref: str, url: str, link_text: str, repo: str = None, ref_icon: str = "🏷️") -> Notification:
    """Build a notification with the same layout for every tracker."""
    lines = [f"{icon} <b>{html.escape(title)}</b>"]
    if repo:
        lines.append(f"📦 {html.escape(repo)}")
    lines.append(f"{ref_icon} <code>{html.escape(ref)}</code>")
    return Notification("\n".join(lines), url, link_text)
