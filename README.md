# SIEM Phish Demo

Minimal demo showing how a Python classifier can send CEF events to a SIEM and trigger a detection.

## What this repo shows
- `emitter.py`: sends a CEF-formatted event over UDP to local syslog
- `ops/rsyslog.conf.sample`: forwards syslog to your collector/agent
- `detections/high_score_with_risky_signin.kql`: Sentinel KQL analytic rule
- `automation/playbook-notify.json`: optional placeholder for a Logic Apps playbook

## Prereqs
- Python 3.10+
- rsyslog (Linux) or another syslog forwarder
- A SIEM endpoint (Microsoft Sentinel with AMA Syslog/CEF, or Splunk HEC if you use the alternate path)

## Run the demo
1. Configure rsyslog with `ops/rsyslog.conf.sample`, update the collector IP, and restart rsyslog.
2. In your SIEM, enable the Syslog/CEF connector (or Splunk HEC).
3. Emit a test event:
   ```
   python emitter.py
   ```
4. Import the KQL rule from `detections/` and verify incidents.

## Security notes
- Do not commit secrets. Use `.env` and environment variables.
- Replace email addresses and URLs with test values.

## Suggested citation in your report
“In Appendix A I include code excerpts that send model decisions to the SIEM and a KQL rule that correlates those events with sign-ins. Appendix B links to this demo repository (siem-phish-demo) that reproduces the integration without exposing any sensitive data.”
