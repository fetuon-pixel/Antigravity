import requests
import time
import json
import os
from datetime import datetime

# Define base paths according to the 3-layer architecture
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TMP_DIR = os.path.join(BASE_DIR, '.tmp')
os.makedirs(TMP_DIR, exist_ok=True)

def fetch_reddit_posts(query, limit=100):
    """
    Fetches the most recent posts from Reddit based on a search query.
    """
    url = f"https://www.reddit.com/search.json?q={query}&sort=new&limit={limit}"
    
    # Reddit requires a unique User-Agent to avoid rate limiting
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 AntigravityBot/1.0'
    }
    
    print(f"Fetching up to {limit} recent posts for query: '{query}'...")
    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 429:
            print("Rate limited by Reddit! Waiting 5 seconds before retry...")
            time.sleep(5)
            response = requests.get(url, headers=headers)
            
        response.raise_for_status()
        data = response.json()
        
        posts = []
        if 'data' in data and 'children' in data['data']:
            for child in data['data']['children']:
                post_data = child['data']
                
                # Calculate engagement as a simple sum of score (upvotes-downvotes) and number of comments
                score = post_data.get('score', 0)
                num_comments = post_data.get('num_comments', 0)
                engagement = score + num_comments
                
                posts.append({
                    'title': post_data.get('title'),
                    'subreddit': post_data.get('subreddit'),
                    'url': f"https://www.reddit.com{post_data.get('permalink')}",
                    'score': score,
                    'num_comments': num_comments,
                    'engagement': engagement,
                    'created_utc': post_data.get('created_utc')
                })
        return posts
    except Exception as e:
        print(f"Error fetching data for '{query}': {e}")
        return []

def get_top_posts(posts, top_n=5):
    """
    Sorts posts by engagement in descending order and returns the top N.
    """
    sorted_posts = sorted(posts, key=lambda x: x['engagement'], reverse=True)
    return sorted_posts[:top_n]

def main():
    queries = ["n8n", "automação"]
    results = {}
    
    for query in queries:
        # Step 1: Fetch recent posts
        posts = fetch_reddit_posts(query, limit=100)
        
        print(f"-> Found {len(posts)} posts for '{query}'.")
        
        # Step 2: Get top posts by engagement
        top_posts = get_top_posts(posts, top_n=5)
        results[query] = top_posts
        
        # Respect API Rate limits
        time.sleep(2)
        
    # Step 3: Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_filename = f"reddit_top_engagement_{timestamp}.json"
    output_path = os.path.join(TMP_DIR, output_filename)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
        
    print(f"\nResults successfully saved to: {output_path}\n")
    print("=" * 50)
    
    # Step 4: Display summary
    for query, top_posts in results.items():
        print(f"\n🏆 TOP 5 POSTS FOR: '{query.upper()}' 🏆")
        print("-" * 50)
        
        if not top_posts:
            print("No posts found.")
            continue
            
        for i, post in enumerate(top_posts, 1):
            date_str = datetime.fromtimestamp(post['created_utc']).strftime('%d/%m/%Y %H:%M') if post.get('created_utc') else 'Unknown'
            print(f"{i}. [{post['subreddit']}] {post['title']}")
            print(f"   ❤️  Engagement: {post['engagement']} (Score: {post['score']} | Comentários: {post['num_comments']})")
            print(f"   📅 Data: {date_str}")
            print(f"   🔗 URL: {post['url']}")
            print()

if __name__ == "__main__":
    main()
