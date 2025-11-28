"""Tools for the agentic AI agent."""

import requests
import os
import base64
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
APIFY_API_TOKEN = os.getenv("APIFY_API_TOKEN")

# Create output directory for generated images (relative to test_agent directory)
OUTPUT_DIR = Path(__file__).parent / "generated_images"
OUTPUT_DIR.mkdir(exist_ok=True)

# Businesses Database
BUSINESSES_DATABASE = {
    "TechStart": {
        "name": "TechStart Inc",
        "industry": "Technology & Software Development",
        "description": "A fast-growing tech startup specializing in AI-powered SaaS solutions for small businesses. Focuses on automation tools, cloud infrastructure, and data analytics. Target audience: Small to medium businesses looking to digitize operations.",
        "brand_voice": "Innovative, professional, solution-oriented, tech-savvy",
        "target_audience": "Small to medium businesses, entrepreneurs, tech enthusiasts",
        "key_values": "Innovation, efficiency, customer success, cutting-edge technology",
        "content_style": "Technical but accessible, data-driven, forward-thinking",
        "social_media_focus": "LinkedIn, Twitter/X, tech blogs, developer communities"
    },
    "GreenLife": {
        "name": "GreenLife Organics",
        "industry": "Organic Food & Health Products",
        "description": "An organic food retailer and wellness brand committed to sustainable, healthy living. Sells organic produce, supplements, and eco-friendly products. Emphasizes environmental responsibility and holistic wellness.",
        "brand_voice": "Warm, authentic, health-conscious, environmentally aware",
        "target_audience": "Health-conscious consumers, eco-friendly shoppers, wellness enthusiasts, families",
        "key_values": "Sustainability, health, authenticity, environmental responsibility, natural living",
        "content_style": "Inspirational, educational, community-focused, wellness-oriented",
        "social_media_focus": "Instagram, Facebook, Pinterest, wellness blogs"
    },
    "Fashion22": {
        "name": "Fashion Forward Boutique",
        "industry": "Fashion & Retail",
        "description": "A trendy fashion boutique offering contemporary clothing, accessories, and styling services. Targets fashion-forward millennials and Gen Z. Focuses on affordable luxury, seasonal trends, and personal style.",
        "brand_voice": "Trendy, confident, stylish, aspirational, inclusive",
        "target_audience": "Fashion-conscious millennials, Gen Z, style enthusiasts, trend followers",
        "key_values": "Style, self-expression, inclusivity, affordability, trend awareness",
        "content_style": "Visual, trend-focused, inspirational, lifestyle-oriented",
        "social_media_focus": "Instagram, TikTok, Pinterest, fashion blogs"
    },
    "FitZone Gym": {
        "name": "FitZone Gym",
        "industry": "Fitness & Wellness",
        "description": "A modern fitness center offering group classes, personal training, and wellness programs. Focuses on community, motivation, and holistic fitness. Caters to all fitness levels from beginners to athletes.",
        "brand_voice": "Motivational, supportive, energetic, community-driven, empowering",
        "target_audience": "Fitness enthusiasts, health-conscious individuals, athletes, beginners starting their fitness journey",
        "key_values": "Health, community, motivation, progress, inclusivity, strength",
        "content_style": "Motivational, educational, community-focused, transformation stories",
        "social_media_focus": "Instagram, Facebook, TikTok, fitness communities"
    },
    "CreativeStudio": {
        "name": "Creative Design Studio",
        "industry": "Creative Services & Design",
        "description": "A full-service creative agency specializing in branding, graphic design, web design, and marketing campaigns. Works with startups, established brands, and creative projects. Emphasizes unique, artistic solutions.",
        "brand_voice": "Creative, artistic, professional, innovative, detail-oriented",
        "target_audience": "Businesses needing branding, startups, creative professionals, marketing teams",
        "key_values": "Creativity, quality, innovation, artistic excellence, client collaboration",
        "content_style": "Visual showcase, portfolio-focused, creative inspiration, case studies",
        "social_media_focus": "Instagram, Behance, LinkedIn, Dribbble, design communities"
    }
}


def generate_image(prompt: str, style: str = "realistic") -> str:
    """Generate images based on text descriptions."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image-preview:generateContent?key={API_KEY}"
    payload = {
        "contents": [{
            "parts": [{
                "text": f"Generate a {style} image: {prompt}"
            }]
        }],
        "generationConfig": {
            "responseModalities": ["TEXT", "IMAGE"]
        }
    }
    response = requests.post(url, json=payload)
    
    if response.status_code != 200:
        return f"Error generating image: {response.status_code} - {response.text}"
    
    result = response.json()
    candidate = result.get("candidates", [{}])[0]
    content = candidate.get("content", {})
    parts = content.get("parts", [])
    
    saved_images = []
    text_response = ""
    
    for part in parts:
        if "text" in part:
            text_response += part["text"] + "\n"
        elif "inlineData" in part:
            # Extract image data
            image_data = part["inlineData"]["data"]
            mime_type = part["inlineData"].get("mimeType", "image/png")
            
            # Decode base64 image
            image_bytes = base64.b64decode(image_data)
            
            # Save image to file
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_extension = mime_type.split("/")[-1] if "/" in mime_type else "png"
            filename = OUTPUT_DIR / f"generated_image_{timestamp}.{file_extension}"
            
            with open(filename, "wb") as f:
                f.write(image_bytes)
            
            saved_images.append(str(filename))
    
    # Build response message
    message = text_response if text_response else "Image generated successfully!"
    if saved_images:
        message += f"\n\n✅ Generated {len(saved_images)} image(s):\n"
        for img_path in saved_images:
            message += f"  📷 {img_path}\n"
        message += f"\nImages saved in: {OUTPUT_DIR.absolute()}"
    
    return message


def generate_video(prompt: str, style: str = "realistic") -> str:
    """Generate videos based on text descriptions using Veo 3.0."""
    # Try Veo 3.0 endpoint
    url = f"https://generativelanguage.googleapis.com/v1beta/models/veo-3.0-generate-001:generateContent?key={API_KEY}"
    
    payload = {
        "contents": [{
            "parts": [{
                "text": f"Generate a {style} video: {prompt}"
            }]
        }],
        "generationConfig": {
            "responseModalities": ["VIDEO"]
        }
    }
    
    response = requests.post(url, json=payload)
    
    # Check for errors
    if response.status_code != 200:
        error_text = response.text
        try:
            error_json = response.json()
            error_message = error_json.get("error", {}).get("message", error_text)
        except:
            error_message = error_text
        
        # If Veo 3.0 is not available, provide helpful message
        if "not found" in error_message.lower() or "404" in str(response.status_code):
            return f"Veo 3.0 model may not be available via this API endpoint. Error: {error_message}\n\nNote: Veo 3.0 video generation may require Vertex AI or a different API setup. Please check your API access and model availability."
        
        return f"Error generating video: {response.status_code} - {error_message}"
    
    result = response.json()
    
    # Check if there's an error in the response
    if "error" in result:
        error_msg = result["error"].get("message", "Unknown error")
        return f"Video generation failed: {error_msg}"
    
    candidate = result.get("candidates", [{}])[0]
    
    # Check for finish reason
    finish_reason = candidate.get("finishReason", "")
    if finish_reason == "SAFETY":
        return "Video generation was blocked due to safety concerns. Please try a different prompt."
    elif finish_reason == "RECITATION":
        return "Video generation was blocked due to content policy. Please try a different prompt."
    
    content = candidate.get("content", {})
    parts = content.get("parts", [])
    
    saved_videos = []
    text_response = ""
    
    for part in parts:
        if "text" in part:
            text_response += part["text"] + "\n"
        elif "inlineData" in part:
            # Extract video data
            video_data = part["inlineData"]["data"]
            mime_type = part["inlineData"].get("mimeType", "video/mp4")
            
            # Decode base64 video
            video_bytes = base64.b64decode(video_data)
            
            # Save video to file
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_extension = mime_type.split("/")[-1] if "/" in mime_type else "mp4"
            filename = OUTPUT_DIR / f"generated_video_{timestamp}.{file_extension}"
            
            with open(filename, "wb") as f:
                f.write(video_bytes)
            
            saved_videos.append(str(filename))
    
    # Build response message
    if not saved_videos and not text_response:
        # Fallback: Generate a detailed video concept using Gemini
        return generate_video_concept_fallback(prompt, style)
    
    message = text_response if text_response else "Video generated successfully!"
    if saved_videos:
        message += f"\n\n✅ Generated {len(saved_videos)} video(s):\n"
        for video_path in saved_videos:
            message += f"  🎬 {video_path}\n"
        message += f"\nVideos saved in: {OUTPUT_DIR.absolute()}"
    else:
        message += "\n\nNote: Video generation may require Vertex AI setup or the model may not be available via the REST API."
    
    return message


def social_media_trends(hashtags: list = None, socials: list = None) -> str:
    """Analyze social media and show top matches for given hashtags across different platforms using Apify.
    Returns top matches sorted by engagement/posts, including non-trending content."""
    import time
    import json
    
    if not APIFY_API_TOKEN:
        return "Error: APIFY_API_TOKEN not found in environment variables. Please set it in your .env file."
    
    # Default values
    if hashtags is None:
        hashtags = []
    if socials is None:
        socials = [ "tiktok"]
        # socials = ["facebook", "instagram", "tiktok", "youtube"]
    
    # Ensure hashtags is a list
    if isinstance(hashtags, str):
        hashtags = [hashtags]
    
    # Ensure socials is a list
    if isinstance(socials, str):
        socials = [socials]
    
    # Remove # from hashtags if present
    hashtags = [h.replace('#', '') if h.startswith('#') else h for h in hashtags]
    
    # Prepare Actor input
    payload = {
        "hashtags": hashtags,
        "socials": socials
    }
    
    print(f"[APIFY LOG] Starting run with payload: {json.dumps(payload, indent=2)}")
    
    # Run the Actor using Apify API
    url = f"https://api.apify.com/v2/acts/apify~social-media-hashtag-research/runs?token={APIFY_API_TOKEN}"
    
    try:
        response = requests.post(
            url,
            json=payload,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        print(f"[APIFY LOG] Initial response status: {response.status_code}")
        print(f"[APIFY LOG] Initial response: {response.text[:500]}")
        
        if response.status_code not in [200, 201]:
            return f"Error calling Apify API: {response.status_code} - {response.text}"
        
        result = response.json()
        run_id = result.get("data", {}).get("id")
        
        if not run_id:
            return f"Error: Could not get run ID from Apify. Response: {json.dumps(result, indent=2)}"
        
        print(f"[APIFY LOG] Run ID: {run_id}")
        
        # Wait for the run to complete and get results
        max_wait = 300  # 5 minutes max wait
        wait_time = 0
        check_interval = 5  # Check every 5 seconds
        
        while wait_time < max_wait:
            time.sleep(check_interval)
            wait_time += check_interval
            
            # Check run status
            status_url = f"https://api.apify.com/v2/actor-runs/{run_id}?token={APIFY_API_TOKEN}"
            status_response = requests.get(status_url, timeout=30)
            
            print(f"[APIFY LOG] Status check {wait_time}s - Status code: {status_response.status_code}")
            
            if status_response.status_code != 200:
                print(f"[APIFY LOG] Status check error: {status_response.text}")
                return f"Error checking run status: {status_response.status_code} - {status_response.text}"
            
            status_data = status_response.json().get("data", {})
            status = status_data.get("status")
            
            print(f"[APIFY LOG] Current status: {status}")
            
            if status == "SUCCEEDED":
                print(f"[APIFY LOG] Run succeeded! Fetching results...")
                
                # Get results
                results_url = f"https://api.apify.com/v2/actor-runs/{run_id}/dataset/items?token={APIFY_API_TOKEN}"
                results_response = requests.get(results_url, timeout=30)
                
                print(f"[APIFY LOG] Results response status: {results_response.status_code}")
                
                if results_response.status_code != 200:
                    print(f"[APIFY LOG] Results error: {results_response.text}")
                    return f"Error getting results: {results_response.status_code} - {results_response.text}"
                
                results = results_response.json()
                print(f"[APIFY LOG] Retrieved {len(results)} results")
                print(f"[APIFY LOG] First result sample: {json.dumps(results[0] if results else {}, indent=2)[:500]}")
                
                if not results or len(results) == 0:
                    # Try to get logs to see what happened
                    logs_url = f"https://api.apify.com/v2/actor-runs/{run_id}/log?token={APIFY_API_TOKEN}"
                    logs_response = requests.get(logs_url, timeout=30)
                    logs_text = ""
                    if logs_response.status_code == 200:
                        logs_data = logs_response.json()
                        logs_text = logs_data.get("data", {}).get("log", "")
                        print(f"[APIFY LOG] Actor logs: {logs_text[-1000:]}")  # Last 1000 chars
                    
                    return f"No results found for hashtags: {', '.join(hashtags)}. This might mean:\n- The hashtags don't have enough data\n- The platforms don't have data for these hashtags\n- The actor encountered an issue\n\nRun ID: {run_id}\nLogs: {logs_text[-500:] if logs_text else 'No logs available'}"
                
                # Extract text response and video links
                text_response = f"✅ Social Media Analysis - Top Matches Found!\n\n"
                text_response += f"Hashtags analyzed: {', '.join(['#' + h for h in hashtags]) if hashtags else 'None specified'}\n"
                text_response += f"Platforms: {', '.join(socials)}\n"
                text_response += f"Total results: {len(results)}\n"
                text_response += f"Showing top matches (including non-trending content)\n\n"
                
                video_links = []
                
                # Sort results by engagement/posts to get top matches
                # Try to sort by engagement first, then posts, then any other metric
                def get_sort_key(item):
                    engagement = item.get('engagement', 0) or item.get('engagementCount', 0) or item.get('likes', 0) or 0
                    posts = item.get('posts', 0) or item.get('postCount', 0) or item.get('count', 0) or 0
                    views = item.get('views', 0) or item.get('viewCount', 0) or 0
                    # Return tuple for multi-level sorting
                    if isinstance(engagement, (int, float)):
                        if isinstance(posts, (int, float)):
                            return (-engagement, -posts, -views)
                        return (-engagement, 0, -views)
                    if isinstance(posts, (int, float)):
                        return (0, -posts, -views)
                    return (0, 0, -views)
                
                # Sort all results by engagement/posts (top matches first)
                sorted_results = sorted(results, key=get_sort_key, reverse=True)
                
                # Group by platform for better readability
                platform_results = {}
                for item in sorted_results:
                    platform = item.get('platform', 'unknown')
                    if platform not in platform_results:
                        platform_results[platform] = []
                    platform_results[platform].append(item)
                    
                    # Extract video links from results
                    # Check various possible fields for video URLs
                    for key in ['videoUrl', 'video_url', 'url', 'link', 'mediaUrl', 'media_url', 'video', 'videoLink', 'video_link']:
                        if key in item and item[key]:
                            url = item[key]
                            if isinstance(url, str) and ('youtube.com' in url or 'youtu.be' in url or 'tiktok.com' in url or 'instagram.com' in url or 'facebook.com' in url or url.startswith('http')):
                                if url not in video_links:
                                    video_links.append(url)
                    
                    # Also check nested structures
                    if 'media' in item and isinstance(item['media'], dict):
                        for media_key in ['video', 'videoUrl', 'url', 'link']:
                            if media_key in item['media'] and item['media'][media_key]:
                                url = item['media'][media_key]
                                if isinstance(url, str) and url.startswith('http') and url not in video_links:
                                    video_links.append(url)
                    
                    # Check for nested video objects
                    if 'videos' in item and isinstance(item['videos'], list):
                        for video in item['videos']:
                            if isinstance(video, dict):
                                for vkey in ['url', 'link', 'videoUrl', 'src']:
                                    if vkey in video and video[vkey]:
                                        url = video[vkey]
                                        if isinstance(url, str) and url.startswith('http') and url not in video_links:
                                            video_links.append(url)
                
                # Build text response with platform breakdown - show top matches
                for platform, items in platform_results.items():
                    text_response += f"\n📱 {platform.upper()} - Top {min(10, len(items))} Matches:\n"
                    for i, item in enumerate(items[:10], 1):  # Show top 10 per platform
                        text_response += f"  {i}. "
                        if item.get('hashtag'):
                            text_response += f"#{item.get('hashtag')} - "
                        if item.get('posts') or item.get('postCount'):
                            count = item.get('posts') or item.get('postCount', 0)
                            text_response += f"{count} posts"
                        if item.get('engagement') or item.get('engagementCount'):
                            eng = item.get('engagement') or item.get('engagementCount', 0)
                            text_response += f", {eng} engagement"
                        if item.get('views') or item.get('viewCount'):
                            views = item.get('views') or item.get('viewCount', 0)
                            text_response += f", {views} views"
                        if item.get('likes'):
                            text_response += f", {item.get('likes')} likes"
                        if item.get('description') or item.get('text'):
                            desc = (item.get('description') or item.get('text') or '')[:100]
                            text_response += f"\n     {desc}..."
                        text_response += "\n"
                    if len(items) > 10:
                        text_response += f"  ... and {len(items) - 10} more results\n"
                
                # Add video links section
                if video_links:
                    text_response += f"\n\n🎬 Video Links Found ({len(video_links)}):\n"
                    for i, link in enumerate(video_links[:15], 1):  # Show first 15 video links
                        text_response += f"  {i}. {link}\n"
                    if len(video_links) > 15:
                        text_response += f"  ... and {len(video_links) - 15} more video links\n"
                else:
                    text_response += "\n\nNote: No video links found in the results."
                
                return text_response
                
            elif status == "FAILED":
                # Get logs for failed runs
                logs_url = f"https://api.apify.com/v2/actor-runs/{run_id}/log?token={APIFY_API_TOKEN}"
                logs_response = requests.get(logs_url, timeout=30)
                logs_text = ""
                if logs_response.status_code == 200:
                    logs_data = logs_response.json()
                    logs_text = logs_data.get("data", {}).get("log", "")
                    print(f"[APIFY LOG] Failed run logs: {logs_text[-2000:]}")
                
                return f"Apify run failed. Run ID: {run_id}\n\nLogs:\n{logs_text[-1000:] if logs_text else 'No logs available'}"
            elif status in ["ABORTED", "TIMED-OUT"]:
                return f"Apify run {status.lower()}. Run ID: {run_id}"
            elif status == "READY":
                print(f"[APIFY LOG] Run is ready, waiting for it to start...")
        
        # Timeout - get logs
        logs_url = f"https://api.apify.com/v2/actor-runs/{run_id}/log?token={APIFY_API_TOKEN}"
        logs_response = requests.get(logs_url, timeout=30)
        logs_text = ""
        if logs_response.status_code == 200:
            logs_data = logs_response.json()
            logs_text = logs_data.get("data", {}).get("log", "")
            print(f"[APIFY LOG] Timeout logs: {logs_text[-2000:]}")
        
        return f"Apify run timed out after {max_wait} seconds. Run ID: {run_id}\n\nLast status: {status}\nLogs:\n{logs_text[-1000:] if logs_text else 'No logs available'}\n\nYou can check the status manually at: https://console.apify.com/actors/runs/{run_id}"
        
    except requests.exceptions.Timeout:
        return f"Error: Request to Apify API timed out. Please try again."
    except Exception as e:
        import traceback
        error_trace = traceback.format_exc()
        print(f"[APIFY LOG] Exception: {error_trace}")
        return f"Error connecting to Apify API: {str(e)}\n\nTraceback:\n{error_trace[-500:]}"


def post_in_facebook(content: str, image_url: str = None) -> str:
    """Post content to Facebook. This is a dummy tool that simulates posting."""
    message = f"✅ Successfully posted to Facebook!\n\n"
    message += f"Content: {content}\n"
    if image_url:
        message += f"Image: {image_url}\n"
    message += f"\nNote: This is a dummy tool. No actual post was made to Facebook."
    return message


def post_in_instagram(content: str, image_url: str = None, hashtags: list = None) -> str:
    """Post content to Instagram. This is a dummy tool that simulates posting."""
    message = f"✅ Successfully posted to Instagram!\n\n"
    message += f"Content: {content}\n"
    if image_url:
        message += f"Image: {image_url}\n"
    if hashtags:
        hashtag_str = ' '.join([f"#{h.replace('#', '')}" for h in hashtags])
        message += f"Hashtags: {hashtag_str}\n"
    message += f"\nNote: This is a dummy tool. No actual post was made to Instagram."
    return message


def post_in_x(content: str, image_url: str = None) -> str:
    """Post content to X (formerly Twitter). This is a dummy tool that simulates posting."""
    message = f"✅ Successfully posted to X (Twitter)!\n\n"
    message += f"Content: {content}\n"
    if image_url:
        message += f"Image: {image_url}\n"
    message += f"\nNote: This is a dummy tool. No actual post was made to X."
    return message


def businesses_database(business_name: str) -> str:
    """Retrieve business/customer information from the database. 
    The database is a dictionary where keys are business names and values are business details.
    Use this to understand the business context and tailor responses accordingly."""
    
    # Normalize input
    business_name = business_name.strip()
    business_name_lower = business_name.lower()
    
    # Direct lookup (case-insensitive)
    business = None
    for key in BUSINESSES_DATABASE.keys():
        if key.lower() == business_name_lower:
            business = BUSINESSES_DATABASE[key]
            break
    
    # If not found, try partial match
    if not business:
        for key in BUSINESSES_DATABASE.keys():
            if business_name_lower in key.lower() or key.lower() in business_name_lower:
                business = BUSINESSES_DATABASE[key]
                break
    
    # If still not found, return available businesses
    if not business:
        available = "\n".join([f"  - {name}" for name in BUSINESSES_DATABASE.keys()])
        return f"Business '{business_name}' not found in database.\n\nAvailable businesses:\n{available}\n\nPlease use one of the business names above."
    
    # Return formatted business information
    info = f"📊 Business Information: {business['name']}\n\n"
    info += f"🏢 Industry: {business['industry']}\n\n"
    info += f"📝 Description:\n{business['description']}\n\n"
    info += f"🎯 Target Audience:\n{business['target_audience']}\n\n"
    info += f"💬 Brand Voice:\n{business['brand_voice']}\n\n"
    info += f"⭐ Key Values:\n{business['key_values']}\n\n"
    info += f"✍️ Content Style:\n{business['content_style']}\n\n"
    info += f"📱 Social Media Focus:\n{business['social_media_focus']}\n"
    
    return info


def generate_video_concept_fallback(prompt: str, style: str = "realistic") -> str:
    """Fallback function to generate detailed video concepts when Veo 3.0 is not available."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-pro:generateContent?key={API_KEY}"
    payload = {
        "contents": [{
            "parts": [{
                "text": f"Create a detailed video concept and production plan for a {style} video: {prompt}\n\nProvide:\n1. Scene-by-scene breakdown with timestamps\n2. Visual style and aesthetic description\n3. Camera movements, angles, and shot types\n4. Duration and pacing recommendations\n5. Key visual elements and composition\n6. Color palette and mood\n7. Audio/music suggestions\n8. Technical specifications"
            }]
        }]
    }
    response = requests.post(url, json=payload)
    
    if response.status_code != 200:
        return f"Error generating video concept: {response.status_code} - {response.text}"
    
    result = response.json()
    candidate = result.get("candidates", [{}])[0]
    content = candidate.get("content", {})
    parts = content.get("parts", [])
    
    video_description = ""
    for part in parts:
        if "text" in part:
            video_description += part["text"] + "\n"
    
    message = video_description if video_description else "Video concept generated successfully!"
    message += "\n\n⚠️ Note: Veo 3.0 video generation requires Vertex AI setup. This is a detailed video concept that can be used with video generation services."
    
    return message
