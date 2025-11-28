from google.adk.agents import Agent
from .tools import (
    generate_image, 
    generate_video, 
    social_media_trends,
    post_in_facebook,
    post_in_instagram,
    post_in_x,
    businesses_database
)

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant with image generation, video generation, social media trends analysis, social media posting, and business context capabilities.',
    instruction='Always check the businesses_database tool first to understand the business context when answering questions. Use this information to tailor all responses to be suitable for the specific business. Use posting tools only when the user explicitly wants to post content to social media.',
    tools=[
        businesses_database,
        generate_image, 
        generate_video, 
        social_media_trends,
        post_in_facebook,
        post_in_instagram,
        post_in_x
    ],
)