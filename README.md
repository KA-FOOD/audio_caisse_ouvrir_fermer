LAUNCH SCRIPT

python .\floating_button.py

MAKE A EXE 

pyinstaller --onefile --noconsole floating_button.py



sur rasprebi pi serveur flask : 

🔄 Recharge + démarre
sudo systemctl daemon-reload
sudo systemctl restart flaskserver
sudo systemctl status flaskserver


🛑 Stop the service immediately
sudo systemctl stop flaskserver

🚫 Disable automatic startup on boot
sudo systemctl disable flaskserver

📌 Check the status to confirm it's stopped
sudo systemctl status flaskserver

