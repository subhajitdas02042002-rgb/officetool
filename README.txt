Office Network Monitoring - live ping server

1. Install Python 3 on the Windows Server.
2. In this folder run:  pip install -r requirements.txt
3. Start the server:    python app.py
4. Open http://SERVER-IP:5000 in a browser on the office network.

The page shows "Live ping" when the server is reachable. The public IPs added
in the ISP section are pinged for real every 10 seconds. A table turns Dead
after 3 failed pings in a row.

Notes:
- The server must be allowed to send ICMP (ping) through the firewall.
- Many ISP routers block ping. If an IP shows Dead but the line works, that
  is the cause.
- ISP, table and LAN edits made in the page are not saved yet.
- The page has no login. Keep it on the office network.
