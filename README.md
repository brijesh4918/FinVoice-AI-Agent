
# 🏦 FinVoice AI — Banking Voice Agent

> **Created by: Brijesh Kargar**  
> An AI-powered **voice banking agent** that lets customers interact with their bank accounts via natural speech.  
> FinVoice AI provides balance inquiries, loan/credit card offers, and general banking support — all in real-time through conversational voice.

---

## 🎯 Why FinVoice AI?

Traditional banking support can feel slow, with long wait times or endless menu options.  
**FinVoice AI** changes that by combining **Voice + AI + Banking** into a **secure, conversational assistant**.

With FinVoice AI, customers can:
- Ask **“What’s my current balance?”**
- Inquire about **pre-approved loans** or **credit card offers**
- Submit a **new application** (loans, cards, etc.)
- Get answers to **general banking questions**

---

## 🧠 How It Works

FinVoice AI bridges **Twilio Voice (telephony)** and **Deepgram STS (speech-to-speech)** with custom banking functions.

1. **Customer calls** → Audio is streamed from Twilio.  
2. **Deepgram STS** → Transcribes and routes intent.  
3. **Banking Functions** → Executes requests such as balance checks or loan inquiries.  
4. **AI Response** → Converts results into natural speech back to the customer.  

[User Voice] -> [Twilio Call] -> [Deepgram STS] -> [Banking Functions] -> [AI Voice Reply]

---

## 💡 Use Cases

- **Balance Checking**:  
  "What is my account balance right now?"

- **Loan & Credit Offers**:  
  "Do I have any pre-approved loan offers?"  
  "What credit cards can I apply for?"

- **New Applications**:  
  "Apply for a personal loan of $5,000."

- **General Inquiries**:  
  "What are your working hours?"  
  "How do I reset my net banking password?"

---

## ⚙️ Requirements

Before running, make sure you have:

- **Python 3.9+**
- **[Deepgram API Key](https://developers.deepgram.com/)** (Speech-to-Speech)
- **[Twilio Account](https://www.twilio.com/)** (Voice streaming)
- `.env` file with:
  ```bash
  DEEPGRAM_API_KEY=your_api_key_here

	•	Dependencies (install via pip):

pip install websockets python-dotenv requests



⸻

🚀 Getting Started
	1.	Clone the repo

git clone https://github.com/brijesh4918/FinVoice-AI-Agent.git
cd finvoice-ai


	2.	Install dependencies

pip install -r requirements.txt


	3.	Set up environment variables

echo "DEEPGRAM_API_KEY=your_api_key_here" > .env


	4.	Run the agent

python main.py


	5.	Connect with Twilio
	•	Point your Twilio WebSocket to ws://localhost:5000

⸻

🛠 Project Structure

    ├── main.py                # Voice agent server (Twilio <-> Deepgram bridge)
    ├── banking_functions.py   # Banking logic (balance, offers, applications, inquiries)
    ├── config.json            # Agent configuration for Deepgram
    ├── .env                   # API keys & environment variables
    └── README.md              # Documentation


⸻

🔒 Security Note

        •	This project is for educational/demo purposes.
        •	Replace mock endpoints with real banking APIs (e.g., Plaid, Core Banking Systems).
        •	Always use secure authentication & encryption in production.

⸻

✨ Roadmap

        •	Add user authentication (PIN/OTP verification)
        •	Support multi-lingual conversations
        •	Integrate with real banking APIs
        •	Deploy as a cloud service with HTTPS endpoints

⸻

👨‍💻 Author

Brijesh Kargar
Passionate about building AI-powered agents that transform industries like banking, healthcare, and e-commerce.

📌 If you like this project, please star ⭐ the repo and share your feedback!
