import streamlit as st
import google.generativeai as genai

# App UI
st.set_page_config(page_title="Brand Builder", page_icon="🚀")
st.title("🚀 Brand Builder - Business Name & Slogan Generator")
st.markdown("Create compelling brand names and slogans for your business")

# API key input
api_key = st.sidebar.text_input("Enter your Gemini API Key:", type="password")
if not api_key:
    st.info("👈 Please enter your Gemini API key in the sidebar to continue")
    st.stop()

# Configure Gemini
try:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')
except Exception as e:
    st.error("Invalid API key. Please check your API key and try again.")
    st.stop()

# Layout
tab1, tab2, tab3 = st.tabs(["Business Names", "Slogans", "Brand Identity"])

with tab1:
    st.subheader("Generate Business Names")
    
    col1, col2 = st.columns(2)
    with col1:
        industry = st.text_input("Industry/Business Type:", placeholder="e.g., coffee shop, tech startup")
        keywords = st.text_input("Keywords to include (optional):", placeholder="e.g., nexus, apex, prime")
    
    with col2:
        style = st.selectbox("Name Style:", ["Modern", "Classic", "Playful", "Professional", "Luxury"])
        num_names = st.slider("Number of names to generate:", 5, 20, 10)
    
    if st.button("Generate Names", key="name_btn"):
        if industry:
            with st.spinner("Creating unique business names..."):
                prompt = f"""
                Generate {num_names} creative business name ideas for a {industry}.
                Style: {style.lower()}
                Keywords to consider: {keywords if keywords else 'None'}
                
                For each name, provide a brief explanation of why it works for this business.
                Ensure the names are unique, memorable, and appropriate for the industry.
                """
                
                try:
                    response = model.generate_content(prompt)
                    st.success(f"Name ideas for your {industry}:")
                    st.markdown(response.text)
                except Exception as e:
                    st.error("Failed to generate names. Please try again.")
        else:
            st.warning("Please enter an industry/business type")

with tab2:
    st.subheader("Generate Slogans")
    
    business_name = st.text_input("Business Name (optional):", placeholder="If you already have a name")
    industry_slogan = st.text_input("Industry/Business Type:", placeholder="e.g., eco-friendly products")
    slogan_tone = st.selectbox("Slogan Tone:", ["Inspirational", "Funny", "Professional", "Bold", "Trustworthy"])
    
    if st.button("Generate Slogans", key="slogan_btn"):
        if industry_slogan:
            with st.spinner("Crafting catchy slogans..."):
                prompt = f"""
                Generate 10 creative slogan ideas for a {industry_slogan} business.
                Business name: {business_name if business_name else 'Not specified'}
                Tone: {slogan_tone.lower()}
                
                Make the slogans memorable, concise, and effective for the target audience.
                For each slogan, provide a brief explanation of its appeal.
                """
                
                try:
                    response = model.generate_content(prompt)
                    st.success("Slogan ideas:")
                    st.markdown(response.text)
                except Exception as e:
                    st.error("Failed to generate slogans. Please try again.")
        else:
            st.warning("Please enter an industry/business type")

with tab3:
    st.subheader("Brand Identity Suggestions")
    
    brand_name = st.text_input("Business Name:", placeholder="Enter your business name")
    brand_industry = st.text_input("Industry:", placeholder="What does your business do?")
    values = st.multiselect(
        "Core Values:",
        ["Innovation", "Sustainability", "Quality", "Community", "Luxury", "Accessibility", "Trust", "Creativity"]
    )
    
    if st.button("Generate Brand Ideas", key="brand_btn"):
        if brand_name and brand_industry:
            with st.spinner("Developing brand identity concepts..."):
                values_text = ", ".join(values) if values else "Not specified"
                prompt = f"""
                Suggest a comprehensive brand identity for {brand_name}, a {brand_industry}.
                Core values: {values_text}
                
                Provide suggestions for:
                1. Color palette with hex codes
                2. Logo design concepts
                3. Typography recommendations
                4. Brand voice and messaging
                5. Target audience analysis
                
                Make the suggestions cohesive and appropriate for the industry and values.
                """
                
                try:
                    response = model.generate_content(prompt)
                    st.success("Brand identity suggestions:")
                    st.markdown(response.text)
                except Exception as e:
                    st.error("Failed to generate brand ideas. Please try again.")
        else:
            st.warning("Please enter a business name and industry")

# Examples section
st.markdown("---")
st.subheader("Successful Brand Examples")
col1, col2, col3 = st.columns(3)
with col1:
    st.write("**Tech Companies**")
    st.caption("Apple, Google, Tesla")
with col2:
    st.write("**Food & Beverage**")
    st.caption("Starbucks, Coca-Cola, McDonald's")
with col3:
    st.write("**Retail**")
    st.caption("Nike, Amazon, Target")

# Footer
st.markdown("---")
st.caption("Powered by Google Gemini • Brand Builder © 2023")