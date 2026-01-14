# demo_agent.py
# Simple terminal version - Perfect for demo!
# Run: python demo_agent.py

import csv
from datetime import datetime
import time

print("=" * 60)
print("🤖 CREATORBOOST AI AGENT DEMO")
print("=" * 60)
print("For ServiceHive Internship Assignment")
print("=" * 60)

# Knowledge Base
knowledge = {
    "pricing": """💰 PRICING PLANS:
• Basic: $29/month - 1 platform, basic analytics
• Pro: $79/month - 3 platforms, AI suggestions, advanced analytics
• Enterprise: $199/month - All features, priority support
    
💡 Free 14-day trial available!""",
    
    "features": """🚀 FEATURES:
1. Cross-platform scheduling (YouTube, Instagram, TikTok)
2. Advanced analytics & insights
3. AI-powered content suggestions
4. Audience growth tracking
5. Competitor benchmarking""",
    
    "pro": """⭐ PRO PLAN HIGHLIGHTS:
• Price: $79/month (20% off annually)
• Platforms: YouTube + Instagram + TikTok
• AI Content Assistant included
• Priority email support
• Best for growing creators"""
}

# Lead capture function (REQUIRED by assignment)
def mock_lead_capture(name, email, platform):
    print(f"\n✅ [SYSTEM] Lead captured successfully: {name}, {email}, {platform}")
    
    # Save to CSV
    with open("leads.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, email, platform, datetime.now()])
    
    return True

# Conversation flow
user_info = {"name": None, "email": None, "platform": None}

print("\n" + "=" * 60)
print("🎬 DEMO SCRIPT FOR VIDEO RECORDING:")
print("=" * 60)
print("1. Ask: 'What are your pricing plans?'")
print("2. Say: 'I want the Pro plan for my YouTube channel'")
print("3. Provide: Name, Email, YouTube when asked")
print("=" * 60)

print("\n🤖 AI: Hello! I'm CreatorBoost AI Assistant. How can I help?")
print("💡 Try: 'What are your pricing plans?'")

while True:
    print("\n" + "-" * 60)
    
    # Get user input
    user_input = input("👤 YOU: ").strip()
    
    if user_input.lower() in ["exit", "quit"]:
        print("🤖 AI: Thank you! Demo complete.")
        break
    
    # Process input
    input_lower = user_input.lower()
    
    # Show typing effect
    print("🤖 AI: ", end="", flush=True)
    time.sleep(0.5)
    
    # Check for info collection
    if "name is" in input_lower or "i'm " in input_lower:
        user_info["name"] = input_lower.split("name is")[-1].split("i'm ")[-1].strip(" .")
        print(f"Nice to meet you, {user_info['name']}! What's your email address?")
    
    elif "@" in user_input:
        user_info["email"] = user_input
        print("Great! Which creator platform do you use? (YouTube, Instagram, TikTok)")
    
    elif any(p in input_lower for p in ["youtube", "instagram", "tiktok"]):
        if "youtube" in input_lower:
            user_info["platform"] = "YouTube"
        elif "instagram" in input_lower:
            user_info["platform"] = "Instagram"
        else:
            user_info["platform"] = "TikTok"
    
    # Check if lead ready
    elif all(user_info.values()):
        mock_lead_capture(user_info["name"], user_info["email"], user_info["platform"])
        print("🎉 Thank you! Our team will contact you within 24 hours.")
        print("📁 Lead saved to 'leads.csv'")
        user_info = {"name": None, "email": None, "platform": None}  # Reset
    
    # Answer questions
    elif "price" in input_lower or "how much" in input_lower:
        print(knowledge["pricing"])
    
    elif "feature" in input_lower or "what can" in input_lower:
        print(knowledge["features"])
    
    elif "pro" in input_lower:
        print(knowledge["pro"])
    
    elif "trial" in input_lower or "try" in input_lower or "buy" in input_lower:
        print("Great! I'd love to help you get started. What's your name?")
    
    elif "hello" in input_lower or "hi" in input_lower:
        print("Hello! I can help with pricing, features, and getting started with CreatorBoost Pro!")
    
    else:
        print("I can help with pricing, features, and getting started. Try asking about our Pro plan!")
    
    # Show progress
    collected = sum(1 for v in user_info.values() if v)
    if collected > 0:
        print(f"   📊 Progress: {collected}/3 information collected")

print("\n" + "=" * 60)
print("✅ DEMO COMPLETE!")
print("📁 Leads saved to: leads.csv")
print("🎥 Perfect for video submission!")
print("=" * 60)