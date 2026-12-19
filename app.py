
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from hindsight_client import Hindsight

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Customer Support Memory Agent",
    page_icon="🤖"
)

# Main heading
st.title("🤖 Customer Support Memory Agent")
st.write(
    "An AI support assistant that remembers previous customer conversations."
)

# Check API keys
if not os.getenv("HINDSIGHT_API_KEY") or not os.getenv("GROQ_API_KEY"):
    st.error("Please add both API keys to your .env file.")
    st.stop()


# Initialize API clients
@st.cache_resource
def setup_clients():
    h = Hindsight(
        base_url="https://api.hindsight.ai",
        api_key=os.getenv("HINDSIGHT_API_KEY")
    )

    g = Groq(api_key=os.getenv("GROQ_API_KEY"))

    return h, g


hindsight, groq = setup_clients()


# Customer selection
customers = {
    "Customer 001": "customer-001",
    "Customer 002": "customer-002"
}

st.sidebar.title("Customer Support Dashboard")

customer = st.sidebar.selectbox(
    "Select Customer",
    list(customers.keys())
)

bank_id = customers[customer]

st.sidebar.divider()

# Customer profile
st.sidebar.subheader("👤 Customer Profile")
st.sidebar.write(f"**Customer ID:** {bank_id}")
st.sidebar.write(
    "**Status:** Active" if customer == "Customer 001"
    else "**Status:** New Customer"
)

st.sidebar.divider()

# Create customer memory bank
if "created_banks" not in st.session_state:
    st.session_state.created_banks = set()

if bank_id not in st.session_state.created_banks:
    try:
        hindsight.create_bank(
            bank_id=bank_id,
            name=customer,
            background="Memory bank for customer support conversations."
        )
        st.session_state.created_banks.add(bank_id)

    except Exception as e:
        st.error(f"Could not access customer memory bank: {e}")
        st.stop()


# Chat history
if "chats" not in st.session_state:
    st.session_state.chats = {}

if customer not in st.session_state.chats:
    st.session_state.chats[customer] = []


# New conversation button
if st.sidebar.button("➕ New Conversation", use_container_width=True):
    st.session_state.chats[customer] = []
    st.rerun()


# Memory viewer
with st.sidebar.expander("🧠 View Customer Memories"):
    if st.button("Load Stored Memories", key="load_memories"):
        try:
            result = hindsight.list_memories(
                bank_id=bank_id,
                limit=100,
                offset=0
            )

            st.write(f"Total memories: {result.total}")

            if result.items:
                for i, memory in enumerate(result.items, 1):
                    st.markdown(f"**Memory {i}**")
                    st.write(getattr(memory, "text", str(memory)))
                    st.divider()
            else:
                st.info("No memories stored yet.")

        except Exception as e:
            st.error(f"Could not load memories: {e}")


st.sidebar.divider()
st.sidebar.caption("Powered by Hindsight + Groq")


# Display previous messages
for msg in st.session_state.chats[customer]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


# Chat input
prompt = st.chat_input("Describe your issue or ask a question...")

if prompt:

    st.session_state.chats[customer].append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    try:
        # Recall previous customer memories
        memories = hindsight.recall(
            bank_id=bank_id,
            query=prompt
        )

        memory_text = "\n".join(
            item.text for item in memories.results
        )

        # Generate AI response
        response = groq.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a helpful customer support agent. "
                        "Use the customer's previous memories when relevant. "
                        "Never assume information that is not available. "
                        "If there is no previous information, ask politely."
                        f"\nRelevant customer memories:\n{memory_text}"
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        answer = response.choices[0].message.content

        with st.chat_message("assistant"):
            st.write(answer)

        st.session_state.chats[customer].append(
            {"role": "assistant", "content": answer}
        )

        # Store conversation in Hindsight
        hindsight.retain(
            bank_id=bank_id,
            content=f"Customer: {prompt}\nSupport Agent: {answer}",
            context="Customer support conversation"
        )

    except Exception as e:
        st.error(f"Something went wrong: {e}")
