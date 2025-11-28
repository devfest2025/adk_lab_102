# Lab 102: Social Media Content Generation Agent

## Overview

This lab demonstrates a **Social Media Content Generation Agentic AI** built using Google's Agent Development Kit (ADK). The agent helps businesses create engaging social media content by generating images, videos, analyzing trends, and understanding business context to tailor content accordingly.

## What is Agentic AI?

![Agentic AI Hero](assets/hero_tools_make_an_agent.png)

Agentic AI refers to artificial intelligence systems that can autonomously perform tasks by:
- **Understanding user intent** through natural language
- **Making decisions** about which tools to use
- **Executing actions** by calling appropriate functions (image generation, video generation, trend analysis)
- **Reasoning** about business context to create relevant content
- **Following workflows** to ensure content aligns with brand voice and target audience

Unlike traditional content creation tools, this agentic AI system actively uses multiple specialized tools to generate media, analyze trends, and create content that's tailored to specific business needs.

## Architecture

### System Diagram

![Social Media Content Generation Agent Architecture](assets/diagram.png)

### Core Components

```
┌─────────────────────────────────────────┐
│         User Query/Request              │
│  "Create a post for TechStart about     │
│   AI innovation with trending hashtags" │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│      Agent (Gemini 2.5 Flash)          │
│  - Understands user intent              │
│  - Checks business context first        │
│  - Decides which tools to call          │
│  - Generates tailored content           │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│              Tools Layer                │
│  ┌─────────────┐  ┌─────────────┐      │
│  │ Business DB │  │ Gen Image   │      │
│  └─────────────┘  └─────────────┘      │
│  ┌─────────────┐  ┌─────────────┐      │
│  │ Gen Video   │  │ Trends      │      │
│  └─────────────┘  └─────────────┘      │
│  ┌─────────────┐  ┌─────────────┐      │
│  │ Post FB     │  │ Post IG     │      │
│  └─────────────┘  └─────────────┘      │
│  ┌─────────────┐                       │
│  │ Post X      │                       │
│  └─────────────┘                       │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│         External Services               │
│  - Gemini Image Generation API          │
│  - Veo 3.0 Video Generation API         │
│  - Apify Social Media Trends API        │
└─────────────────────────────────────────┘
```

### Agent Configuration

- **Model**: `gemini-2.5-flash`
- **Name**: `root_agent`
- **Type**: Single agent with multiple specialized tools
- **Instruction Strategy**: Business context-first approach (always checks business database before generating content)

## Key Features

### 1. **Business Context Awareness**

The agent is explicitly instructed to **always check the businesses_database tool first** to understand the business context. This ensures:
- Content aligns with brand voice
- Messaging matches target audience
- Style reflects business values
- Industry-appropriate content

### 2. **Seven Specialized Tools**

#### 📊 `businesses_database`
Retrieves comprehensive business information including:
- Industry and description
- Brand voice and tone
- Target audience
- Key values and messaging
- Content style preferences
- Social media focus platforms

**Supported Businesses:**
- TechStart (Technology & Software Development)
- GreenLife Organics (Organic Food & Health Products)
- Fashion Forward Boutique (Fashion & Retail)
- FitZone Gym (Fitness & Wellness)
- Creative Design Studio (Creative Services & Design)

#### 🎨 `generate_image`
Generates images based on text descriptions using Gemini 2.5 Flash Image Generation:
- Supports multiple styles (realistic, artistic, etc.)
- Saves images to `generated_images/` directory
- Returns file paths for generated images
- Timestamped filenames for organization

**Features:**
- High-quality image generation
- Multiple style options
- Automatic file management
- Base64 decoding and saving

#### 🎬 `generate_video`
Generates videos based on text descriptions using Veo 3.0:
- Supports multiple styles (realistic, artistic, etc.)
- Saves videos to `generated_images/` directory
- Fallback to detailed video concept generation if Veo 3.0 unavailable
- Comprehensive video production plans

**Features:**
- Scene-by-scene breakdown
- Visual style recommendations
- Technical specifications
- Audio/music suggestions

#### 📈 `social_media_trends`
Analyzes social media trends using Apify's Social Media Hashtag Research:
- Supports multiple platforms (TikTok, Instagram, Facebook, YouTube)
- Analyzes hashtag performance
- Returns top matches sorted by engagement
- Extracts video links from trending content

**Features:**
- Real-time trend analysis
- Multi-platform support
- Engagement metrics
- Video link extraction
- Top matches identification

#### 📱 `post_in_facebook`
Simulates posting content to Facebook:
- Content text
- Optional image URL
- Dummy implementation for demonstration

#### 📸 `post_in_instagram`
Simulates posting content to Instagram:
- Content text
- Optional image URL
- Hashtag support
- Dummy implementation for demonstration

#### 🐦 `post_in_x`
Simulates posting content to X (formerly Twitter):
- Content text
- Optional image URL
- Dummy implementation for demonstration

### 3. **Intelligent Workflow**

The agent follows a structured workflow:

1. **Business Context Check**: Retrieves business information from database
2. **User Query Analysis**: Understands content requirements
3. **Tool Selection**: Chooses appropriate tools (image/video generation, trend analysis)
4. **Content Generation**: Creates media assets
5. **Trend Analysis**: Researches relevant hashtags and trends
6. **Content Tailoring**: Adapts content to business context
7. **Posting Preparation**: Formats content for social media platforms

### 4. **Context-Aware Content Creation**

The agent considers:
- Business brand voice and tone
- Target audience preferences
- Industry-specific requirements
- Current social media trends
- Platform-specific best practices

## How It Works

### Example Interaction Flow

```
User: "Create a post for TechStart about AI innovation with trending hashtags"

Agent Process:
1. Calls businesses_database("TechStart")
   → Retrieves TechStart business context:
     - Industry: Technology & Software Development
     - Brand voice: Innovative, professional, solution-oriented
     - Target: Small to medium businesses
   
2. Analyzes: Need AI innovation content + trending hashtags
   
3. Calls social_media_trends(hashtags=["AI", "innovation"], socials=["tiktok"])
   → Retrieves trending content and hashtag data
   
4. Calls generate_image("AI innovation concept for tech startup", style="realistic")
   → Generates and saves image
   
5. Generates tailored post content:
   - Uses TechStart's brand voice
   - Incorporates trending hashtags
   - Aligns with target audience
   - Includes generated image
```

### Agent Instructions

The agent is configured with strict instructions:

```
Always check the businesses_database tool first to understand the business 
context when answering questions. Use this information to tailor all responses 
to be suitable for the specific business. Use posting tools only when the user 
explicitly wants to post content to social media.
```

This ensures the agent:
- **Always understands business context** before generating content
- **Tailors all responses** to match brand voice and audience
- **Only posts when explicitly requested** (respects user intent)

## Technical Implementation

### Dependencies

- `google-adk`: Google Agent Development Kit
- `python-dotenv`: Environment variable management
- `requests`: HTTP requests for API calls

### Environment Variables

Required environment variables (set in `.env` file):
- `GEMINI_API_KEY`: Google Gemini API key for image/video generation
- `APIFY_API_TOKEN`: Apify API token for social media trends analysis

### Project Structure

```
lab_102/
├── __init__.py              # Package initialization
├── agent.py                  # Agent definition and configuration
├── tools.py                  # Tool implementations
├── requirements.txt          # Python dependencies
├── assets/                   # Images and diagrams
│   ├── hero_tools_make_an_agent.png
│   └── diagram.png
├── generated_images/         # Output directory for generated media
│   ├── generated_image_*.png
│   └── generated_video_*.mp4
└── README.md                 # This file
```

### Agent Definition

The agent is defined in `agent.py` with:
- Model specification (`gemini-2.5-flash`)
- Name and description
- Detailed instructions for business context awareness
- Tool registration (7 tools)

### Tool Implementation

Tools are implemented in `tools.py` with:
- Function definitions with type hints
- Comprehensive docstrings
- API integration (Gemini, Veo 3.0, Apify)
- Error handling and validation
- File management for generated media
- Business database (in-memory, can be replaced with external database)

## Use Cases

1. **Image Generation**: "Generate a professional image for GreenLife about organic farming"
2. **Video Generation**: "Create a video concept for FitZone Gym workout motivation"
3. **Trend Analysis**: "What are the trending hashtags for fashion on TikTok?"
4. **Complete Content Creation**: "Create a social media post for Fashion Forward about summer trends with trending hashtags"
5. **Multi-Platform Content**: "Generate content for TechStart to post on Instagram, Facebook, and X"

## Advantages of Agentic AI Approach

1. **Context Awareness**: Understands business needs before generating content
2. **Multi-Modal Generation**: Creates both images and videos
3. **Trend Integration**: Incorporates real-time social media trends
4. **Brand Consistency**: Ensures all content aligns with brand voice
5. **Workflow Automation**: Handles complex multi-step content creation
6. **Extensibility**: Easy to add new tools or platforms

## API Integrations

### Gemini Image Generation
- **Endpoint**: `gemini-2.5-flash-image-preview:generateContent`
- **Capabilities**: High-quality image generation from text prompts
- **Output**: Base64-encoded images saved to local directory

### Veo 3.0 Video Generation
- **Endpoint**: `veo-3.0-generate-001:generateContent`
- **Capabilities**: Video generation from text prompts
- **Note**: May require Vertex AI setup for full functionality
- **Fallback**: Detailed video concept generation if unavailable

### Apify Social Media Trends
- **Actor**: `apify~social-media-hashtag-research`
- **Capabilities**: Multi-platform hashtag and trend analysis
- **Platforms**: TikTok, Instagram, Facebook, YouTube
- **Output**: Trending content, engagement metrics, video links

## Future Enhancements

Potential improvements:
- Integration with real social media APIs (Meta, Twitter/X, Instagram)
- Advanced video editing capabilities
- Content scheduling and calendar management
- A/B testing for content performance
- Analytics and performance tracking
- Multi-agent collaboration (specialized agents for different platforms)
- Content library and asset management
- Automated content repurposing across platforms

## Getting Started

### Prerequisites

- Python 3.8+
- Google ADK installed
- Gemini API key
- Apify API token (optional, for trend analysis)

### Installation

```bash
pip install -r requirements.txt
```

### Configuration

1. Create a `.env` file in the project root:
```env
GEMINI_API_KEY=your_gemini_api_key_here
APIFY_API_TOKEN=your_apify_token_here
```

2. Ensure the `generated_images/` directory exists (created automatically)

### Usage

```python
from lab_102.agent import root_agent

# The agent can be integrated into your application
# and used to handle user queries about social media content creation

# Example: Generate content for a business
response = root_agent.run(
    "Create a post for TechStart about AI innovation with trending hashtags"
)
```

## Generated Media

All generated images and videos are saved in the `generated_images/` directory with timestamped filenames:
- Images: `generated_image_YYYYMMDD_HHMMSS.png`
- Videos: `generated_video_YYYYMMDD_HHMMSS.mp4`

## Key Takeaways

This lab demonstrates:
- ✅ Building agentic AI systems with Google ADK
- ✅ Business context-aware content generation
- ✅ Multi-modal media generation (images and videos)
- ✅ Integration with external APIs (Gemini, Apify)
- ✅ Social media trend analysis and integration
- ✅ Brand-consistent content creation
- ✅ Best practices for agent instructions and workflows

---

**Note**: This is a demonstration lab. The social media posting tools are dummy implementations. In production, you would integrate with real social media APIs. The business database can be replaced with a real database or CRM system.

