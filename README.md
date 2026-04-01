\#  AI-Assisted Incident Response Bot



\##  Overview



An AI-powered incident response system that integrates monitoring alerts with automated Root Cause Analysis (RCA) suggestions and Slack notifications.



\##  Architecture



Alert → Flask API → AI → Slack



\##  Features



\* Alert ingestion via webhook

\* AI-generated RCA suggestions

\* Slack notifications

\* Secure secret handling using environment variables



\##  Tech Stack



\* Python (Flask)

\* OpenAI API

\* Slack Webhooks



\##  How to Run



1\. Install dependencies:

&#x20;  pip install -r requirements.txt



2\. Run app:

&#x20;  python app.py



\## Sample Alert



{

"alerts": \[

{

"labels": {"instance": "server1"},

"annotations": {"summary": "CPU usage high"}

}

]

}



