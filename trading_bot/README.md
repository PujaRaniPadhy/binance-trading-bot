Python Trading Bot — Binance Futures Testnet

This is a simple command-line trading bot written in Python.  
It places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).  
Testnet uses fake money, so no real funds are involved.

-------------------------------------

Setup

1. Install Python 3 on your system
2. Install required packages:

   pip install -r requirements.txt

3. Create a Binance Futures Testnet account
4. Generate API Key and Secret Key
5. Create a file named .env and add:

   API_KEY=your_api_key
   API_SECRET=your_secret_key

-------------------------------------

How to Run

Open terminal in the project folder and run:

   python main.py

-------------------------------------

Input Details

The program will ask for:

Symbol  → example: BTCUSDT  
Side    → BUY or SELL  
Type    → MARKET or LIMIT  
Quantity → amount to trade  
Price   → required only for LIMIT orders  

-------------------------------------

Project Files

client.py — connects to Binance Testnet  
orders.py — places market and limit orders  
validators.py — checks user input  
logging_config.py — handles logging  
main.py — main program (CLI)

-------------------------------------

Logs

All activity (orders, responses, errors) is saved in:

logs/app.log

-------------------------------------

Note

This project uses Binance Futures Testnet only (fake money).  
It is for testing and learning purposes.