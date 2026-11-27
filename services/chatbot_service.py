from services.dataset_service import products, data
from services.groq_service import get_groq_response
from services.gemini_service import get_gemini_response


def get_chatbot_response(prompt, model="Groq"):

    store_data = data.to_string(index=False)

    full_prompt = f"""
You are StyleHub's AI Shopping Assistant.

Use this complete store information:
{store_data}

Customer question: {prompt}

Answer in a friendly and professional way.
Do not invent product details or store policies.
Always display prices in Pakistani Rupees (Rs.).

IMPORTANT:
Only use delivery charges and policies written in the dataset.
Standard delivery is Rs. 200.
Free delivery is available on orders above Rs. 8000.
Delivery takes 3 to 5 working days.
Never invent discounts or delivery charges.
If information is unavailable, say you will confirm with customer support.
"""
    if model == "Groq":
        return get_groq_response(full_prompt)

    elif model == "Gemini":
        return get_gemini_response(full_prompt)

    else:
        return "Please select a valid AI model."
if __name__ == "__main__":
    print("Testing StyleHub chatbot...")

    answer = get_chatbot_response(
        "What are the delivery charges?",
        "Groq"
    )

    print("CHATBOT RESPONSE:", repr(answer))