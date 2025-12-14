# Serene - AI Mental Health Companion 🌿

Serene is a compassionate, AI-powered chatbot designed to provide a supportive and non-judgmental space for users to express their feelings. Built with **Flask** and powered by **Google's Gemini Pro**, it offers empathetic active listening and includes safety mechanisms to detect crisis situations.

## ✨ Features
*   **Empathetic Conversations**: Uses a specialized system prompt to ensure responses are validating, soothing, and supportive.
*   **Crisis Safety**: Automatically detects keywords related to self-harm or suicide and provides immediate resources (e.g., 988 lifeline).
*   **Beautiful UI**: A premium, "glassmorphism" design with a calming teal & slate color palette.
*   **Dark Mode**: Fully supported dark/light theme toggle.
*   **Responsive**: Works seamlessly on mobile and desktop.
*   **Real-time Typing**: Smooth typing indicators for a natural conversational feel.

## 🛠️ Tech Stack
*   **Backend**: Python (Flask)
*   **AI Engine**: Google Gemini Pro (via `google-generativeai`)
*   **Frontend**: HTML5, Vanilla CSS3 (Variables, Flexbox), JavaScript (ES6+)

## 🚀 Getting Started

### Prerequisites
*   Python 3.8+
*   A Google Gemini API Key (Get one [here](https://makersuite.google.com/app/apikey))

### Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/yourusername/mental-health-chatbot.git
    cd mental-health-chatbot
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure API Key**
    *   Rename `.env.example` (or create new) to `.env`:
        ```bash
        # Create a file named .env
        GEMINI_API_KEY=your_api_key_here
        ```

4.  **Run the application**
    ```bash
    python app.py
    ```

5.  **Chat**
    Open your browser to `http://localhost:5000`.

## ⚠️ Disclaimer
**Serene is an AI prototype and is NOT a replacement for professional mental health care.**
If you or someone you know is in immediate danger, please call emergency services or a crisis hotline immediately.
*   **US**: Call or text 988
*   **International**: Please find your local emergency number.

## 📄 License
This project is open-source and available under the MIT License.
