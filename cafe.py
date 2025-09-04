import streamlit as st
import random
import pandas as pd

st.title("Advanced Cafe Instagram Post Generator")

# Input
menu = st.text_area("Enter your menu items or specials (separate with commas)")

# Caption templates with different tones
caption_templates = {
    "friendly": [
        "Come enjoy our {item}! ☕🍰 Perfect for your coffee break. #CafeVibes #CoffeeLovers #DubaiEats",
        "{item} is ready to make your day sweeter! 😋 #InstaFood #CafeDubai #FoodieLife"
    ],
    "funny": [
        "{item} so good, even Mondays feel better! 😂☕ #DailySpecial #CafeMood #DubaiFoodies",
        "Don’t blame us if you finish the {item} in one bite! 😜 #CoffeeTime #SweetTreats #DubaiEats"
    ],
    "promotional": [
        "Special offer on {item} today! Grab it before it's gone. 🏃‍♂️☕ #CafeDeals #DubaiFood #InstaFood",
        "Limited time! Enjoy {item} at our cafe today. 🍩 #DailySpecial #FoodieLife #DubaiCafe"
    ]
}

# Extra hashtags
extra_hashtags = ["#CoffeeLovers", "#DubaiEats", "#CafeVibes", "#FoodieLife", "#InstaFood", "#DailySpecial", "#SweetTreats", "#CafeDubai"]

# Button
if st.button("Generate Posts"):
    items = [item.strip() for item in menu.split(",") if item.strip()]
    if not items:
        st.write("Please enter at least one menu item or special.")
    else:
        all_posts = []
        st.subheader("Generated Instagram Posts:")
        for i, item in enumerate(items, 1):
            for _ in range(3):  # generate 3 options per item
                tone = random.choice(list(caption_templates.keys()))
                caption = random.choice(caption_templates[tone]).format(item=item)
                hashtags = " ".join(random.sample(extra_hashtags, 4))
                suggested_day = random.choice(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
                suggested_time = random.choice(["10 AM", "12 PM", "3 PM", "5 PM", "7 PM"])
                full_caption = f"{caption} {hashtags}"
                st.write(f"{i}. {full_caption} 🗓 {suggested_day} at {suggested_time} | Tone: {tone}")
                all_posts.append([item, full_caption, suggested_day, suggested_time, tone])
        
        # Export to CSV
        df = pd.DataFrame(all_posts, columns=["Menu Item", "Caption", "Suggested Day", "Suggested Time", "Tone"])
        df.to_csv("generated_cafe_posts.csv", index=False)
        st.success("All posts saved to 'generated_cafe_posts.csv'")
