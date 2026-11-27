
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Spice Corner Chatbot",
    page_icon="🌶️"
)

# Business heading
st.title("🌶️ Spice Corner")
st.subheader("Customer Support Chatbot")

st.write("Welcome! I am your virtual assistant. How can I help you?")

# Chatbot response function
def get_response(user_message):

    message = user_message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! Welcome to Spice Corner. How can I help you?"

    elif "product" in message:
        return "We sell Garam Masala, Red Chilli, Black Pepper and Cumin."

    elif "price" in message:
        return "Our spices start from Rs. 150. Please ask about a specific product."

    elif "delivery" in message:
        return "We deliver orders within 3 to 5 working days."

    elif "payment" in message:
        return "We accept Cash on Delivery and Bank Transfer."

    elif "timing" in message or "open" in message:
        return "Our business hours are 9 AM to 8 PM."

    elif "contact" in message:
        return "You can contact Spice Corner through our business support team."

    elif "thank" in message:
        return "You're welcome! Thank you for choosing Spice Corner."

    elif "bye" in message:
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I didn't understand. Please ask about products, prices, delivery or payment."


# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Customer input
user_input = st.chat_input("Type your message here...")

if user_input:

    # Display customer message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    # Generate chatbot response
    response = get_response(user_input)

    # Display chatbot response
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    with st.chat_message("assistant"):
        st.write(response)
