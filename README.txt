SR AI AGENT STUDIO — STREAMLIT PROJECT

CONTENTS
- app.py: bilingual Streamlit landing page and enquiry form
- SR_AI_Agent_Studio_Agents.json: agent catalogue
- assets/: five locally stored business illustrations
- requirements.txt: Python dependencies

RUN ON WINDOWS
1. Extract this ZIP.
2. Open the extracted folder in File Explorer.
3. Click the folder address bar, type cmd, and press Enter.
4. Run:
   py -m pip install -r requirements.txt
   py -m streamlit run app.py

ENQUIRY WEBHOOK
The app sends form submissions by POST to:
https://jsp511.app.n8n.cloud/webhook/sr-agent-studio-enquiry

In n8n, make sure the workflow is saved and active/published, the Webhook node uses POST, and its Production URL exactly matches the URL above. Check the n8n Executions page to confirm incoming requests. If you use a Respond to Webhook node, configure the Webhook node's response mode accordingly.

PRIVACY
The enquiry form sends the submitted contact and business details to your n8n webhook. Tell customers how their details will be used and protect access to your n8n workflow and execution data.

TESTIMONIALS
The five testimonial quotes shown are sample placeholder copy for layout preview, not verified customer reviews. Replace them with genuine customer feedback and obtain permission before publishing.

IMAGES
Business illustrations are included locally in assets/, so no external image download is needed for those visuals. Google Fonts are optional; a system font fallback is provided.
