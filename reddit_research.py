import os
import praw

SUBREDDITS = ["StableDiffusion", "comfyui", "LocalLLaMA"]
QUERIES = [
    "ComfyUI Wan video workflow settings",
    "SwarmUI Wan I2V settings",
    "HunyuanVideo ComfyUI best settings",
    "GGUF Wan video speed quality",
    "IPAdapter FaceID video identity ComfyUI",
]

reddit = praw.Reddit(
    client_id=os.environ["REDDIT_CLIENT_ID"],
    client_secret=os.environ["REDDIT_CLIENT_SECRET"],
    user_agent=os.environ.get(
        "REDDIT_USER_AGENT",
        "personal-video-gen-research/1.0"
    ),
)

for sub in SUBREDDITS:
    subreddit = reddit.subreddit(sub)
    for query in QUERIES:
        for post in subreddit.search(query, sort="new", time_filter="year", limit=10):
            print({
                "subreddit": sub,
                "query": query,
                "title": post.title,
                "score": post.score,
                "num_comments": post.num_comments,
                "url": f"https://reddit.com{post.permalink}",
                "created_utc": post.created_utc,
            })
