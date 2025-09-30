import socket
import os

# Simple event emitter that formats a CEF record and sends it to local syslog.
# rsyslog should forward to your collector/agent.
SCORE = float(os.getenv("SCORE", "0.97"))
SENDER = os.getenv("SENDER", "alice@hawaii.edu")
TARGET = os.getenv("TARGET", "help@hawaii.edu")
URL = os.getenv("URL", "https://example.com/login")
SYSLOG_HOST = os.getenv("SYSLOG_HOST", "127.0.0.1")
SYSLOG_PORT = int(os.getenv("SYSLOG_PORT", "514"))

sev = 10 if SCORE >= 0.95 else 5
cef = (
    f"CEF:0|UH-Phish|Classifier|1.0|phish.prediction|Model verdict|{sev}|"
    f"cs1Label=model;cs1=distilbert cs2Label=score;cs2={SCORE} "
    f"suser={SENDER} duser={TARGET} request={URL} msg=Predicted phishing"
)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(cef.encode(), (SYSLOG_HOST, SYSLOG_PORT))
sock.close()
print("Sent CEF event to", SYSLOG_HOST, SYSLOG_PORT)
