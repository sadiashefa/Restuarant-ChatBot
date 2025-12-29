# 🍽 Restaurant ChatBot  
_A conversational restaurant ordering assistant with database integration & email confirmation_  

## 📌 Overview  
This Python-based chatbot acts as a virtual restaurant assistant.  
It lets customers view the menu, place orders through natural language conversation, stores them in a **MySQL database**, and sends **email confirmations**.  

It uses **scikit-learn** (`TfidfVectorizer` + `LogisticRegression`) to understand user input and maintain conversation flow.  

---

## ✨ Features  
- **📜 Menu Handling** – Displays available items and prices.  
- **🛒 Order Taking** – Detects menu items in conversation and builds orders dynamically.  
- **💬 Context-Aware** – Remembers customer details (name, address, email) until order completion.  
- **💾 Database Storage** – Saves orders into a MySQL database for record-keeping.  
- **📧 Email Confirmation** – Sends a confirmation email with order details and total price.  
- **🔄 Conversation Flow** – Handles greetings, goodbyes, and order cancellation.  

---

## 🛠 Tech Stack  
- **Language:** Python 3  
- **Libraries:**  
  - `scikit-learn` – Natural Language Processing & classification  
  - `mysql-connector-python` – MySQL integration  
  - `smtplib` – Email sending  
  - `email.mime` – Email formatting  

---

## 📂 Database Setup  

### Create MySQL Database & Table  
```sql
CREATE DATABASE restaurant_chatbot;

USE restaurant_chatbot;

CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    address VARCHAR(255),
    order_items TEXT,
    total_price DECIMAL(10, 2)
);
```

---

## ⚙️ Configuration  
1. **MySQL Credentials**  
   Edit the following in `bot2.py` to match your setup:  
   ```python
   self.db_connection = mysql.connector.connect(
       host="localhost",
       user="root",
       password="",
       database="restaurant_chatbot"
   )
   ```

2. **Email Settings**  
   Update `from_email`, `password`, and SMTP settings in `send_confirmation_email()` with your Gmail credentials.  
   You may need to enable **App Passwords** in your Gmail account.  

---

## 🚀 Installation & Usage  

1. **Clone Repository**  
   ```bash
   git clone https://github.com/yourusername/restaurant-chatbot.git
   cd restaurant-chatbot
   ```

2. **Install Dependencies**  
   ```bash
   pip install scikit-learn mysql-connector-python
   ```

3. **Run the Chatbot**  
   ```bash
   python bot2.py
   ```

4. **Chat Example**  
   ```
   Bot: Welcome to our restaurant! How can I assist you today?
   You: I would like a pizza
   Bot: Added Pizza to your order. Would you like to add something else?
   ```

---

## 📧 Email Confirmation Example  
```
Subject: Order Confirmation

Hello John,

Thank you for your order! Your order ID is #1234.
Your order will be delivered to 123 Main Street.
Total Amount: BDT 150

We hope you enjoy your meal!

Best regards,  
Your Restaurant
```

---

## 🖼 Future Improvements  
- ✅ Integrate payment gateway  
- ✅ Add web interface (Flask/Django)  
- ✅ Expand NLP training for better intent recognition  
