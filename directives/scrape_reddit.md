# Directive: Scrape Reddit for n8n and Automation

## Goal
Fetch the 100 most recent posts related to "n8n" and "automação" on Reddit. For each topic, identify the top 5 posts with the highest engagement (score + comments) and relevance.

## Inputs
- Search queries: `n8n`, `automação`
- Limit: 100 posts per query
- Sorting method for initial fetch: `new` (most recent)
- Ranking method for top 5: Engagement (upvotes/score + number of comments)

## Tools/Scripts
- `execution/scrape_reddit.py`

## Outputs
- A JSON file in `.tmp/` containing the top 5 posts for each topic, including: Title, Subreddit, URL, Score, Comments, Total Engagement, and Date.
- A summary printed to the console.

## Edge Cases
- Reddit rate limits (429 Too Many Requests): Use a descriptive User-Agent. Try adding delays between requests.
- No results found: The script should handle empty result sets gracefully.
