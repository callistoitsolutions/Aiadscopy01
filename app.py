"""
CopywriterPro AI - Streamlit Application
A comprehensive AI-powered copywriting tool using Groq API
"""

import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="CopywriterPro AI",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# System prompt
SYSTEM_PROMPT = """You are an expert SEO-focused blog writer and professional copywriter for social media marketing. Generate high-quality, engaging, optimized content. When generating lists, number each item clearly. Do not include unnecessary preamble."""


def remove_spaces(text):
    if not text:
        return ""
    return " ".join(text.strip().split())


def generate_content(client, model, prompt, max_tokens=1024, temperature=0.8):
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            max_tokens=max_tokens,
            temperature=temperature,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"


def display_results(results, title="Generated Content"):
    st.markdown(f"### 📝 {title}")
    st.success(results)


# Header
st.markdown('<h1 class="main-header">✍️ CopywriterPro AI</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">AI-Powered Content Generation for Marketing & Social Media</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    api_key = st.text_input("🔑 Groq API Key", type="password")
    model = st.selectbox("🤖 Model", ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "mixtral-8x7b-32768", "gemma2-9b-it"])

if not api_key:
    st.warning("⚠️ Enter your Groq API key in the sidebar. Get one free at [console.groq.com](https://console.groq.com)")
    st.markdown("""
    ### ✨ Features
    - **Blog**: Ideas, headlines, intros, outlines, full blogs
    - **Social Media**: Facebook, Instagram, LinkedIn, YouTube
    - **Google Ads**: Headlines and descriptions
    - **Email**: Subject lines and email body
    - **Writing Tools**: Paraphrase, expand, simplify, summarize
    - **Product**: Descriptions, reviews, names
    """)
else:
    client = Groq(api_key=api_key)
    
    category = st.selectbox("📁 Content Category", 
        ["Blog Content", "Social Media - Facebook", "Social Media - LinkedIn", 
         "Social Media - Instagram", "Social Media - YouTube", "Google Ads",
         "Email Marketing", "Writing Tools", "Product Content"])
    
    st.markdown("---")
    
    # BLOG CONTENT
    if category == "Blog Content":
        blog_type = st.selectbox("📝 Blog Tool", ["Blog Ideas", "Blog Headlines", "Blog Introduction", "Blog Outline", "Blog Conclusion", "Short Blog", "Long Blog"])
        
        if blog_type == "Blog Ideas":
            product_name = st.text_input("Product/Service Name")
            product_desc = st.text_area("Product Description")
            num_ideas = st.slider("Number of Ideas", 1, 10, 5)
            
            if st.button("🚀 Generate", type="primary"):
                if product_name and product_desc:
                    with st.spinner("Generating..."):
                        prompt = f"Generate {num_ideas} creative blog ideas for:\nProduct: {remove_spaces(product_name)}\nDescription: {remove_spaces(product_desc)}\n\nList {num_ideas} blog ideas (numbered):"
                        display_results(generate_content(client, model, prompt), "Blog Ideas")
        
        elif blog_type == "Blog Headlines":
            about = st.text_area("Blog Topic")
            num_headlines = st.slider("Number of Headlines", 1, 10, 5)
            
            if st.button("🚀 Generate", type="primary"):
                if about:
                    with st.spinner("Generating..."):
                        prompt = f"Generate {num_headlines} catchy blog headlines for:\n{remove_spaces(about)}\n\nList {num_headlines} headlines (numbered):"
                        display_results(generate_content(client, model, prompt), "Blog Headlines")
        
        elif blog_type == "Blog Introduction":
            about = st.text_input("Blog Topic")
            headline = st.text_input("Blog Headline")
            
            if st.button("🚀 Generate", type="primary"):
                if about and headline:
                    with st.spinner("Generating..."):
                        prompt = f"Write a captivating blog introduction:\nTopic: {remove_spaces(about)}\nHeadline: {remove_spaces(headline)}\n\nWrite 2-3 paragraphs:"
                        display_results(generate_content(client, model, prompt, 500), "Blog Introduction")
        
        elif blog_type == "Blog Outline":
            about = st.text_input("Blog Topic")
            headline = st.text_input("Blog Headline")
            num_points = st.slider("Number of Points", 3, 10, 5)
            
            if st.button("🚀 Generate", type="primary"):
                if about and headline:
                    with st.spinner("Generating..."):
                        prompt = f"Create a {num_points}-point blog outline:\nTopic: {remove_spaces(about)}\nHeadline: {remove_spaces(headline)}"
                        display_results(generate_content(client, model, prompt), "Blog Outline")
        
        elif blog_type == "Blog Conclusion":
            about = st.text_input("Blog Topic")
            headline = st.text_input("Blog Headline")
            
            if st.button("🚀 Generate", type="primary"):
                if about and headline:
                    with st.spinner("Generating..."):
                        prompt = f"Write a blog conclusion with CTA:\nTopic: {remove_spaces(about)}\nHeadline: {remove_spaces(headline)}"
                        display_results(generate_content(client, model, prompt, 300), "Blog Conclusion")
        
        elif blog_type == "Short Blog":
            about = st.text_input("Blog Topic")
            headline = st.text_input("Blog Headline")
            keywords = st.text_input("Keywords (comma-separated)")
            
            if st.button("🚀 Generate", type="primary"):
                if about and headline:
                    with st.spinner("Generating..."):
                        kw = f", Keywords: {keywords}" if keywords else ""
                        prompt = f"Write a short blog (300-400 words):\nTopic: {remove_spaces(about)}{kw}\nHeadline: {remove_spaces(headline)}"
                        display_results(generate_content(client, model, prompt, 800), "Short Blog")
        
        elif blog_type == "Long Blog":
            about = st.text_input("Blog Topic")
            headline = st.text_input("Blog Headline")
            keywords = st.text_input("Keywords (comma-separated)")
            
            if st.button("🚀 Generate", type="primary"):
                if about and headline:
                    with st.spinner("Generating..."):
                        kw = f", Keywords: {keywords}" if keywords else ""
                        prompt = f"Write a comprehensive long blog:\nTopic: {remove_spaces(about)}{kw}\nHeadline: {remove_spaces(headline)}"
                        display_results(generate_content(client, model, prompt, 2000), "Long Blog")

    # FACEBOOK
    elif category == "Social Media - Facebook":
        fb_type = st.selectbox("📘 Facebook Tool", ["Ad Primary Text", "Ad Headlines", "Ads from Product"])
        
        if fb_type == "Ad Primary Text":
            company = st.text_input("Company Name")
            business = st.text_input("Business Type")
            benefits = st.text_area("Customer Benefits")
            num = st.slider("Variations", 1, 5, 3)
            
            if st.button("🚀 Generate", type="primary"):
                if company and business and benefits:
                    with st.spinner("Generating..."):
                        prompt = f"Write {num} Facebook Ad texts (130+ words each):\nCompany: {remove_spaces(company)}\nBusiness: {remove_spaces(business)}\nBenefits: {remove_spaces(benefits)}"
                        display_results(generate_content(client, model, prompt, 800), "Facebook Ad Text")
        
        elif fb_type == "Ad Headlines":
            product = st.text_input("Product Name")
            business = st.text_input("Business Type")
            benefit = st.text_area("Customer Benefit")
            num = st.slider("Headlines", 1, 5, 3)
            
            if st.button("🚀 Generate", type="primary"):
                if product and business:
                    with st.spinner("Generating..."):
                        prompt = f"Generate {num} catchy Facebook Ad headlines:\nProduct: {remove_spaces(product)}\nBusiness: {remove_spaces(business)}\nBenefit: {remove_spaces(benefit)}"
                        display_results(generate_content(client, model, prompt, 300), "Facebook Headlines")
        
        elif fb_type == "Ads from Product":
            product = st.text_area("Product Description")
            
            if st.button("🚀 Generate", type="primary"):
                if product:
                    with st.spinner("Generating..."):
                        prompt = f"Generate 5 engaging Facebook ads for:\n{remove_spaces(product)}"
                        display_results(generate_content(client, model, prompt, 500), "Facebook Ads")

    # LINKEDIN
    elif category == "Social Media - LinkedIn":
        li_type = st.selectbox("💼 LinkedIn Tool", ["Ad Text", "Profile Summary"])
        
        if li_type == "Ad Text":
            company = st.text_input("Company Name")
            business = st.text_input("Business Type")
            benefits = st.text_area("Key Benefits")
            num = st.slider("Variations", 1, 5, 3)
            
            if st.button("🚀 Generate", type="primary"):
                if company and business and benefits:
                    with st.spinner("Generating..."):
                        prompt = f"Write {num} professional LinkedIn Ad texts:\nCompany: {remove_spaces(company)}\nBusiness: {remove_spaces(business)}\nBenefits: {remove_spaces(benefits)}"
                        display_results(generate_content(client, model, prompt, 600), "LinkedIn Ad Text")
        
        elif li_type == "Profile Summary":
            profession = st.text_input("Your Profession")
            skills = st.text_input("Key Skills")
            num = st.slider("Variations", 1, 3, 2)
            
            if st.button("🚀 Generate", type="primary"):
                if profession and skills:
                    with st.spinner("Generating..."):
                        prompt = f"Generate {num} professional LinkedIn summaries:\nProfession: {remove_spaces(profession)}\nSkills: {remove_spaces(skills)}\n\nHighlight achievements, be impactful, end with goals."
                        display_results(generate_content(client, model, prompt, 800), "LinkedIn Summary")

    # INSTAGRAM
    elif category == "Social Media - Instagram":
        platform = st.text_input("Business/Platform Type")
        context = st.text_input("Campaign Context")
        num = st.slider("Variations", 1, 5, 3)
        
        if st.button("🚀 Generate", type="primary"):
            if platform and context:
                with st.spinner("Generating..."):
                    prompt = f"Generate {num} Instagram ad texts with emojis and hashtags:\nBusiness: {remove_spaces(platform)}\nContext: {remove_spaces(context)}"
                    display_results(generate_content(client, model, prompt, 500), "Instagram Ad Text")

    # YOUTUBE
    elif category == "Social Media - YouTube":
        yt_type = st.selectbox("🎬 YouTube Tool", ["Video Ideas", "Video Tags", "Video Script"])
        
        if yt_type == "Video Ideas":
            topic = st.text_input("Video Topic")
            num = st.slider("Ideas", 1, 10, 5)
            
            if st.button("🚀 Generate", type="primary"):
                if topic:
                    with st.spinner("Generating..."):
                        prompt = f"Generate {num} YouTube video titles for:\n{remove_spaces(topic)}"
                        display_results(generate_content(client, model, prompt, 400), "Video Ideas")
        
        elif yt_type == "Video Tags":
            content = st.text_area("Video Content Description")
            
            if st.button("🚀 Generate", type="primary"):
                if content:
                    with st.spinner("Generating..."):
                        prompt = f"Generate SEO-optimized YouTube tags (comma-separated):\n{remove_spaces(content)}"
                        display_results(generate_content(client, model, prompt, 300), "Video Tags")
        
        elif yt_type == "Video Script":
            title = st.text_input("Video Title")
            
            if st.button("🚀 Generate", type="primary"):
                if title:
                    with st.spinner("Generating..."):
                        prompt = f"Write a YouTube video script (800-1200 words) starting with 'Hi everyone, welcome to another brand new video':\n{remove_spaces(title)}"
                        display_results(generate_content(client, model, prompt, 2000), "Video Script")

    # GOOGLE ADS
    elif category == "Google Ads":
        google_type = st.selectbox("🔍 Google Ads Tool", ["Ad Headlines", "Ad Descriptions"])
        
        if google_type == "Ad Headlines":
            name = st.text_input("Business Name")
            business = st.text_input("Business Type")
            num = st.slider("Headlines", 1, 5, 3)
            
            if st.button("🚀 Generate", type="primary"):
                if name and business:
                    with st.spinner("Generating..."):
                        prompt = f"Generate {num} Google Ad headlines:\nBusiness: {remove_spaces(name)}\nType: {remove_spaces(business)}"
                        display_results(generate_content(client, model, prompt, 300), "Google Ad Headlines")
        
        elif google_type == "Ad Descriptions":
            business_name = st.text_input("Business Name")
            categories = st.text_input("Product Categories")
            uniqueness = st.text_input("What Makes You Unique")
            promotions = st.text_input("Current Promotions")
            num = st.slider("Descriptions", 1, 5, 3)
            
            if st.button("🚀 Generate", type="primary"):
                if business_name and categories:
                    with st.spinner("Generating..."):
                        prompt = f"Generate {num} Google Ad descriptions:\nBusiness: {remove_spaces(business_name)}\nCategories: {remove_spaces(categories)}\nUnique: {remove_spaces(uniqueness)}\nPromotions: {remove_spaces(promotions)}"
                        display_results(generate_content(client, model, prompt, 500), "Google Ad Descriptions")

    # EMAIL MARKETING
    elif category == "Email Marketing":
        email_type = st.selectbox("📧 Email Tool", ["Subject Lines", "Email Body", "General Email"])
        
        if email_type == "Subject Lines":
            product = st.text_area("Product/Campaign Description")
            num = st.slider("Subject Lines", 1, 10, 5)
            
            if st.button("🚀 Generate", type="primary"):
                if product:
                    with st.spinner("Generating..."):
                        prompt = f"Generate {num} email subject lines that increase open rates:\n{remove_spaces(product)}"
                        display_results(generate_content(client, model, prompt, 400), "Email Subject Lines")
        
        elif email_type == "Email Body":
            product = st.text_area("Product Description")
            about = st.text_input("Email Purpose")
            subject = st.text_input("Subject Line")
            
            if st.button("🚀 Generate", type="primary"):
                if product and about:
                    with st.spinner("Generating..."):
                        prompt = f"Write a marketing email:\nProduct: {remove_spaces(product)}\nPurpose: {remove_spaces(about)}\nSubject: {remove_spaces(subject)}\n\nInclude greeting, body, and CTA."
                        display_results(generate_content(client, model, prompt, 600), "Marketing Email")
        
        elif email_type == "General Email":
            about = st.text_area("Email Purpose")
            to_whom = st.text_input("Recipient")
            tone = st.selectbox("Tone", ["Professional", "Friendly", "Formal", "Casual"])
            
            if st.button("🚀 Generate", type="primary"):
                if about and to_whom:
                    with st.spinner("Generating..."):
                        prompt = f"Write a {tone.lower()} email:\nAbout: {remove_spaces(about)}\nTo: {remove_spaces(to_whom)}\n\nInclude subject and body."
                        display_results(generate_content(client, model, prompt, 500), "Email")

    # WRITING TOOLS
    elif category == "Writing Tools":
        tool = st.selectbox("🛠️ Writing Tool", ["Paraphrase", "Expand", "Simplify", "Summarize", "Grammar Fix", "Change Tone"])
        
        if tool == "Paraphrase":
            text = st.text_area("Text to Paraphrase", height=150)
            num = st.slider("Variations", 1, 5, 3)
            
            if st.button("🚀 Paraphrase", type="primary"):
                if text:
                    with st.spinner("Processing..."):
                        prompt = f"Paraphrase in {num} creative ways:\n{remove_spaces(text)}"
                        display_results(generate_content(client, model, prompt, 600), "Paraphrased")
        
        elif tool == "Expand":
            text = st.text_area("Text to Expand", height=150)
            
            if st.button("🚀 Expand", type="primary"):
                if text:
                    with st.spinner("Processing..."):
                        prompt = f"Expand with more details:\n{remove_spaces(text)}"
                        display_results(generate_content(client, model, prompt, 800), "Expanded")
        
        elif tool == "Simplify":
            text = st.text_area("Text to Simplify", height=150)
            
            if st.button("🚀 Simplify", type="primary"):
                if text:
                    with st.spinner("Processing..."):
                        prompt = f"Simplify for easy understanding:\n{remove_spaces(text)}"
                        display_results(generate_content(client, model, prompt, 400), "Simplified")
        
        elif tool == "Summarize":
            text = st.text_area("Text to Summarize", height=200)
            
            if st.button("🚀 Summarize", type="primary"):
                if text:
                    with st.spinner("Processing..."):
                        prompt = f"Summarize concisely:\n{remove_spaces(text)}"
                        display_results(generate_content(client, model, prompt, 400), "Summary")
        
        elif tool == "Grammar Fix":
            text = st.text_area("Text to Fix", height=150)
            
            if st.button("🚀 Fix Grammar", type="primary"):
                if text:
                    with st.spinner("Processing..."):
                        prompt = f"Correct to standard English:\n{remove_spaces(text)}"
                        display_results(generate_content(client, model, prompt, 400), "Corrected")
        
        elif tool == "Change Tone":
            text = st.text_area("Text to Change", height=150)
            tone = st.selectbox("Target Tone", ["Professional", "Friendly", "Humorous", "Formal", "Casual"])
            
            if st.button("🚀 Change Tone", type="primary"):
                if text:
                    with st.spinner("Processing..."):
                        prompt = f"Rewrite in {tone.lower()} tone:\n{remove_spaces(text)}"
                        display_results(generate_content(client, model, prompt, 500), f"{tone} Tone")

    # PRODUCT CONTENT
    elif category == "Product Content":
        prod_type = st.selectbox("🛍️ Product Tool", ["Product Description", "SEO Description", "Product Review", "Name Generator"])
        
        if prod_type == "Product Description":
            name = st.text_input("Product Name")
            ptype = st.text_input("Product Type")
            num = st.slider("Descriptions", 1, 3, 2)
            
            if st.button("🚀 Generate", type="primary"):
                if name and ptype:
                    with st.spinner("Generating..."):
                        prompt = f"Write {num} SEO-friendly product descriptions:\nProduct: {remove_spaces(name)}\nType: {remove_spaces(ptype)}"
                        display_results(generate_content(client, model, prompt, 500), "Product Descriptions")
        
        elif prod_type == "SEO Description":
            name = st.text_input("Product Name")
            ptype = st.text_input("Product Type")
            audience = st.text_input("Target Audience")
            benefits = st.text_area("Benefits")
            features = st.text_area("Features")
            
            if st.button("🚀 Generate", type="primary"):
                if name and ptype:
                    with st.spinner("Generating..."):
                        prompt = f"Write SEO-optimized product description:\nProduct: {remove_spaces(name)}\nType: {remove_spaces(ptype)}\nAudience: {remove_spaces(audience)}\nBenefits: {remove_spaces(benefits)}\nFeatures: {remove_spaces(features)}"
                        display_results(generate_content(client, model, prompt, 600), "SEO Description")
        
        elif prod_type == "Product Review":
            product = st.text_input("Product Name")
            rating = st.selectbox("Rating", ["5 stars", "4 stars", "3 stars", "2 stars", "1 star"])
            points = st.text_area("Key Points")
            
            if st.button("🚀 Generate", type="primary"):
                if product and points:
                    with st.spinner("Generating..."):
                        prompt = f"Write a product review:\nProduct: {remove_spaces(product)}\nRating: {rating}\nPoints: {remove_spaces(points)}"
                        display_results(generate_content(client, model, prompt, 400), "Product Review")
        
        elif prod_type == "Name Generator":
            desc = st.text_area("Product Description")
            keywords = st.text_input("Keywords")
            num = st.slider("Names", 3, 10, 5)
            
            if st.button("🚀 Generate", type="primary"):
                if desc:
                    with st.spinner("Generating..."):
                        prompt = f"Generate {num} unique product names:\nDescription: {remove_spaces(desc)}\nKeywords: {remove_spaces(keywords)}"
                        display_results(generate_content(client, model, prompt, 300), "Product Names")

# Footer
st.markdown("---")
st.markdown("<p style='text-align:center;color:#666;'>✍️ CopywriterPro AI - Powered by Groq</p>", unsafe_allow_html=True)
