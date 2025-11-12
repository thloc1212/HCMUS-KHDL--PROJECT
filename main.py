from googleapiclient.discovery import build
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
import re
import os
from dotenv import load_dotenv

# ============= SETUP =============
# Get API from env variable
load_dotenv()
API_KEY = os.getenv('YOUTUBE_API_KEY') 
print(f"Using YouTube API Key: {API_KEY}")
youtube = build('youtube', 'v3', developerKey=API_KEY)

# ============= CONFIG =============
SEARCH_QUERIES = [
    'python tutorial',
    'machine learning',
    'data science',
    'web development',
    'javascript tutorial',
    'programming tips',
    'coding tutorial',
    'algorithm'
]

MAX_RESULTS_PER_QUERY = 10 # change it to ... when acctually running baby
VIDEOS_DATA = []

# ============= HELPER FUNCTIONS =============

def parse_duration(duration_str):
    """Convert ISO 8601 duration to total seconds
    Example: PT1H23M45S -> 5025 seconds
    """
    try:
        pattern = r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?'
        match = re.match(pattern, duration_str)
        if not match:
            return 0
        hours, minutes, seconds = match.groups()
        hours = int(hours) if hours else 0
        minutes = int(minutes) if minutes else 0
        seconds = int(seconds) if seconds else 0
        total_seconds = hours * 3600 + minutes * 60 + seconds
        return total_seconds
    except:
        return 0

def get_channel_stats(channel_id):
    """Get channel statistics: subscriber_count, total_views, video_count"""
    try:
        request = youtube.channels().list(
            part='statistics,snippet',
            id=channel_id
        )
        response = request.execute()
        
        if response['items']:
            channel = response['items'][0]
            stats = channel['statistics']
            return {
                'subscriber_count': int(stats.get('subscriberCount', 0)),
                'channel_view_count': int(stats.get('viewCount', 0)),
                'video_count': int(stats.get('videoCount', 0)),
                'channel_created_at': channel['snippet']['publishedAt']
            }
    except:
        pass
    
    return {
        'subscriber_count': 0,
        'channel_view_count': 0,
        'video_count': 0,
        'channel_created_at': None
    }

def get_video_details(video_id):
    """Get detailed video statistics"""
    try:
        request = youtube.videos().list(
            part='statistics,contentDetails,snippet,status',
            id=video_id
        )
        response = request.execute()
        
        if response['items']:
            video = response['items'][0]
            return video
    except:
        pass
    
    return None

# ============= MAIN SCRAPING =============

def scrape_youtube_videos():
    """Scrape YouTube videos with multiple queries"""
    
    for query in SEARCH_QUERIES:
        print(f"\n{'='*60}")
        print(f"Searching for: {query}")
        print(f"{'='*60}")
        
        results_count = 0
        page_token = None
        
        # Paginate through search results
        while results_count < MAX_RESULTS_PER_QUERY:
            try:
                # Search request
                request = youtube.search().list(
                    part='id,snippet',
                    q=query,
                    type='video',
                    maxResults=50,  # Max 50 per page
                    order='relevance',
                    pageToken=page_token,
                    publishedAfter='2023-01-01T00:00:00Z',  # Last 2 years
                    relevanceLanguage='en'
                )
                
                search_response = request.execute()
                
                # Extract video IDs
                video_ids = [item['id']['videoId'] for item in search_response.get('items', [])]
                
                if not video_ids:
                    break
                
                # Get detailed stats for each video
                details_request = youtube.videos().list(
                    part='statistics,contentDetails,snippet,topicDetails',
                    id=','.join(video_ids)
                )
                details_response = details_request.execute()
                
                # Process each video
                for video in details_response.get('items', []):
                    try:
                        video_id = video['id']
                        stats = video['statistics']
                        snippet = video['snippet']
                        
                        # Get channel stats (1 additional API call per video)
                        channel_id = snippet['channelId']
                        channel_stats = get_channel_stats(channel_id)
                        
                        # Extract features
                        video_data = {
                            # Basic Info
                            'video_id': video_id,
                            'title': snippet['title'],
                            'description': snippet['description'],
                            'channel_id': channel_id,
                            'channel_title': snippet['channelTitle'],
                            'category_id': snippet.get('categoryId', 'Unknown'),
                            
                            # Time Info
                            'publish_date': snippet['publishedAt'],
                            'publish_date_parsed': pd.to_datetime(snippet['publishedAt']),
                            
                            # Duration
                            'duration_iso': video['contentDetails']['duration'],
                            'duration_seconds': parse_duration(video['contentDetails']['duration']),
                            
                            # Engagement Metrics
                            'view_count': int(stats.get('viewCount', 0)),
                            'like_count': int(stats.get('likeCount', 0)),
                            'comment_count': int(stats.get('commentCount', 0)),
                            'favorite_count': int(stats.get('favoriteCount', 0)),
                            
                            # Channel Stats
                            'subscriber_count': channel_stats['subscriber_count'],
                            'channel_view_count': channel_stats['channel_view_count'],
                            'channel_video_count': channel_stats['video_count'],
                            'channel_created_at': channel_stats['channel_created_at'],
                            
                            # Content Info
                            'tags': '|'.join(snippet.get('tags', [])),
                            'caption_status': video['contentDetails'].get('caption', 'unknown'),
                            
                            # Topics
                            'topics': '|'.join(video.get('topicDetails', {}).get('topicCategories', []))
                        }
                        
                        # Calculate derived features
                        if video_data['view_count'] > 0:
                            video_data['like_rate'] = (video_data['like_count'] / video_data['view_count']) * 100
                            video_data['comment_rate'] = (video_data['comment_count'] / video_data['view_count']) * 100
                            video_data['engagement_rate'] = ((video_data['like_count'] + video_data['comment_count']) / video_data['view_count']) * 100
                        else:
                            video_data['like_rate'] = 0
                            video_data['comment_rate'] = 0
                            video_data['engagement_rate'] = 0
                        
                        # Duration categories
                        duration_min = video_data['duration_seconds'] / 60
                        if duration_min < 5:
                            video_data['duration_category'] = 'Short (< 5 min)'
                        elif duration_min < 15:
                            video_data['duration_category'] = 'Medium (5-15 min)'
                        elif duration_min < 30:
                            video_data['duration_category'] = 'Long (15-30 min)'
                        else:
                            video_data['duration_category'] = 'Extra Long (> 30 min)'
                        
                        # Title features
                        video_data['title_length'] = len(video_data['title'])
                        video_data['title_word_count'] = len(video_data['title'].split())
                        
                        VIDEOS_DATA.append(video_data)
                        results_count += 1
                        
                    except Exception as e:
                        print(f"Error processing video: {e}")
                        continue
                
                # Get next page
                page_token = search_response.get('nextPageToken')
                if not page_token or results_count >= MAX_RESULTS_PER_QUERY:
                    break
                
                print(f"Progress: {results_count} videos collected...")
                time.sleep(1)  # Rate limit
                
            except Exception as e:
                print(f"Error in search: {e}")
                break
    
    return VIDEOS_DATA

if __name__ == "__main__":
    # ============= RUN SCRAPING =============

    print("Starting YouTube data scraping...")
    print(f"Target: {len(SEARCH_QUERIES)} queries × {MAX_RESULTS_PER_QUERY} videos = {len(SEARCH_QUERIES) * MAX_RESULTS_PER_QUERY} records")

    videos_data = scrape_youtube_videos()

    print(f"\n{'='*60}")
    print(f"Total videos collected: {len(videos_data)}")
    print(f"{'='*60}\n")

    # ============= SAVE TO CSV =============

    df = pd.DataFrame(videos_data)

    # Drop duplicate videos
    df = df.drop_duplicates(subset=['video_id'], keep='first')

    print(f"After removing duplicates: {len(df)} unique videos")

    # Save to CSV
    output_filename = 'youtube_videos_data.csv'
    df.to_csv(output_filename, index=False, encoding='utf-8')

    print(f"\nData saved to: {output_filename}")
    print(f"\nDataset shape: {df.shape}")
    print(f"\nColumns: {list(df.columns)}")
    print(f"\nSample data:\n{df.head()}")
    print(f"\nData types:\n{df.dtypes}")
    print(f"\nMissing values:\n{df.isnull().sum()}")
