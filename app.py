import os
import streamlit as st

try:
    for key in ["GROQ_API_KEY", "GEMINI_API_KEY"]:
        if key in st.secrets:
            os.environ[key] = st.secrets[key]
except FileNotFoundError:
    pass

from services.chatbot_service import get_chatbot_response
from services.dataset_service import products
st.set_page_config(
    page_title="StyleHub",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ StyleHub")
st.subheader("Your Personal AI Shopping Assistant")
st.markdown("### ✨ Explore Our Collection")
st.write("Discover stylish outfits for every occasion!")
st.markdown("""
Hello and welcome to **StyleHub!** 👋

I'm your personal shopping assistant. I can help you find outfits,
check prices, explore sizes, and answer questions about delivery,
payments, returns and exchanges.

How can I help you today?
""")
st.markdown("### 🛍️ Our Products")

for start in range(0, len(products), 3):
    cols = st.columns(3)

    for col, (_, product) in zip(
        cols, products.iloc[start:start + 3].iterrows()
    ):
        with col:
            with st.container(border=True):
                st.write(f"**{product['name']}**")
                st.write(f"Price: Rs. {product['price']}")
                st.write(f"Category: {product['category']}")
                st.caption(f"Sizes: {product['size']}")
                st.caption(f"Colour: {product['color']}")
model = st.selectbox(
    "Choose your AI Assistant",
    ["Groq", "Gemini"]
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Ask me anything about StyleHub..."):

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = get_chatbot_response(prompt, model)
                st.write(response)

                st.session_state.messages.append(
                    {"role": "assistant", "content": response}
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
