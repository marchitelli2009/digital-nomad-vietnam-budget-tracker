Welcome to Version 2.0 of my Python Command Line Interface (CLI) application! 

This tool is designed for Digital Nomads traveling the world. It helps you track your daily expenses in local currencies, automatically converts them to Euros, and updates your monthly budget in real-time. 

## 🚀 Features
- *Multi-Country Support:* Currently supports tracking in *USA (Dollars), Thailand (Baht), Malaysia (Ringgit), and Vietnam (Dong)*.
- *Dynamic Conversion:* Uses if/elif logic to automatically assign the correct currency name and exchange rate based on your location.
- *Continuous Tracking:* Built with while loops for infinite expense tracking without needing to restart the app.
- *Input Sanitization:* Uses .lower() methods to handle user input flawlessly, regardless of how it's typed (e.g., "USA", "usa", "Usa").
- *DRY Architecture:* Refactored to separate configuration (rules) from execution (math), making the code highly scalable for adding future countries.

## 💻 How to Run It
1. Make sure you have Python installed on your machine.
2. Clone this repository or download the app.py file.
3. Open your terminal and run:
   ```bash
   python app.py'''
