"""Configuration for The Shipping Gazette."""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

# Base directory to scan for git repos
REPOS_BASE_DIR = Path(os.getenv("CHRONICLE_REPOS_DIR", "/Users/michaelmauch/Documents/Development"))

# Output directory
OUTPUT_DIR = Path(__file__).parent / "output"

# How many days back to collect commits
DAYS_BACK = int(os.getenv("CHRONICLE_DAYS_BACK", "7"))

# Anthropic settings
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-haiku-5-5")

# GitHub API
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
GITHUB_USERNAME = os.getenv("GITHUB_USERNAME", "MichiMauch")

# Bitbucket API
BITBUCKET_USERNAME = os.getenv("BITBUCKET_USERNAME", "")
BITBUCKET_API_KEY = os.getenv("BITBUCKET_API_KEY", "")
BITBUCKET_WORKSPACE = os.getenv("BITBUCKET_WORKSPACE", "netnode")

# Repos to exclude from scanning (local mode only)
EXCLUDE_REPOS = {
    "chronicle",
    "node_modules",
    ".git",
}

# Minimum commits for a repo to appear in the chronicle
MIN_COMMITS = 1

# Use API mode (True on server, False for local git scanning)
USE_API = os.getenv("CHRONICLE_USE_API", "false").lower() == "true"

# Newspaper settings
CHRONICLE_TITLE = "The Shipping Gazette"
CHRONICLE_TAGLINE = "Wöchentlich frisch deployt"
AUTHOR_NAME = os.getenv("CHRONICLE_AUTHOR", "Michael Mauch")
# Additional author aliases for matching commits (comma-separated)
AUTHOR_ALIASES = [a.strip() for a in os.getenv("CHRONICLE_AUTHOR_ALIASES", "Michi Mauch,MichiMauch").split(",")]
