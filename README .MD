🤖 Memora – AI Customer Support Agent

An AI-powered customer support assistant that remembers previous customer conversations using Hindsight Cloud and Groq AI.

📌 Project Overview

Traditional customer support chatbots often lose context between conversations. This project addresses that limitation by using long-term memory to remember customer issues and previous support interactions.

The agent retrieves relevant memories when a customer asks a question, allowing it to provide more contextual and personalized responses.

✨ Features

- AI-Powered Support: Generates responses using Groq AI.
- Long-Term Memory: Stores previous conversations using Hindsight Cloud.
- Memory Recall: Retrieves relevant information from earlier interactions.
- Customer Isolation: Maintains separate memory banks for different customers.
- Memory Viewer: Displays stored customer memories.
- New Conversation: Starts a fresh chat without deleting long-term memories.

🛠️ Technologies Used

- Python
- Streamlit
- Hindsight Cloud
- Groq API
- Python Dotenv

⚙️ Installation and Setup

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   cd customer-support-memory-agent
   ```

2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate the environment:

   ```bash
   venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file in the project directory:

   ```env
   HINDSIGHT_API_KEY=your_hindsight_api_key
   GROQ_API_KEY=your_groq_api_key
   ```

6. Run the application:

   ```bash
   streamlit run app.py
   ```

🧪 Example Demonstration

Customer 001: Reports that their laptop overheats during video calls and mentions that the cooling vents have already been cleaned.

Later conversation: The agent recalls the previous issue and provides relevant troubleshooting suggestions.

Customer 002: Cannot access Customer 001's conversation history because each customer has a separate memory bank.

🧠 Role of Hindsight

Hindsight provides the long-term memory functionality:

- Retain: Stores customer-support conversations.
- Recall: Retrieves relevant memories for future questions.
- List Memories: Displays previously stored customer information.

🎯 Objective

To improve customer support experiences through persistent conversational memory, contextual responses and customer-specific information management.

👩‍💻 Project

**Customer Support Memory Agent**

Built using Python, Streamlit, Hindsight Cloud and Groq AI.
