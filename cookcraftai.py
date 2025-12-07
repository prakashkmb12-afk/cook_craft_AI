import streamlit as st
import google.generativeai as genai

genai.configure(api_key="AIzaSyBsfMyZQgtDeKOD8OtNFPR_slJciWNRcso")

model = genai.GenerativeModel("models/gemini-1.5-flash")

st.set_page_config(page_title="CookCraft AI", layout="centered")
st.title("CookCraft AI – Personalized Smart Recipe Assistant")

st.markdown("Welcome to CookCraft AI, your smart kitchen buddy for quick and personalized recipes.")

with st.form("recipe_form"):
    ingredients = st.text_input("Enter ingredients you have (comma-separated):", "eggs, bread, onion")
    cuisine = st.selectbox("Choose a cuisine type:", ["Any", "Indian", "Chinese", "Italian", "Mexican"])
    diet = st.selectbox("Choose a dietary preference:", ["Any", "Vegetarian", "High-Protein", "Vegan", "Low-carb"])
    submitted = st.form_submit_button("Generate Recipe")

if submitted:
    with st.spinner("Generating your recipe..."):
        prompt = f"""
You are a professional chef. Create a detailed, tasty recipe using: {ingredients}.
Cuisine: {cuisine}, Diet: {diet}.

Include:
1. Recipe Title
2. Ingredients List
3. Step-by-step Instructions
4. Optional Tips or Variations.
"""

        try:
            response = model.generate_content(prompt)
            st.success("Recipe Generated Successfully!")
            st.markdown("### Your Custom Recipe")
            st.markdown(response.text)

        except Exception as e:
            st.error(f"Unexpected error: {e}")
