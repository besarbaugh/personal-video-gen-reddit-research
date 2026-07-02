# Personal Video Gen Reddit Research

Minimal Python script for collecting recent Reddit search results related to local video generation workflows and settings.

## Setup

Create a Reddit API app at https://www.reddit.com/prefs/apps and export your credentials:

```bash
export REDDIT_CLIENT_ID='your-client-id'
export REDDIT_CLIENT_SECRET='your-client-secret'
export REDDIT_USER_AGENT='personal-video-gen-research/1.0 by u/your_username'
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run:

```bash
python reddit_research.py
```

The script searches these subreddits:

- StableDiffusion
- comfyui
- LocalLLaMA

And prints dictionaries containing subreddit, query, title, score, comment count, URL, and created timestamp.
