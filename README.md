# SRAIAGentStudio Streamlit Landing Page

A bilingual (English + Telugu) blue-themed landing page with service pricing, small-business benefits, five horizontally scrollable business example cards, and an embedded n8n enquiry chat.

## Files
- `app.py` — Streamlit landing page and embedded n8n chat widget
- `content.json` — editable services, prices, benefits and business examples
- `assets/` — locally bundled SVG illustrations for the carousel
- `requirements.txt` — Python dependency
- `.streamlit/secrets.toml.example` — optional webhook configuration example

## Run locally
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Extract the ZIP.
2. Upload the complete folder contents to a GitHub repository. Keep `assets/` and `.streamlit/`.
3. In Streamlit Community Cloud, create an app from that repository.
4. Set the main file path to `app.py`.
5. Deploy.

## n8n chat connection
The landing page is configured with the chat webhook supplied by the site owner:
`https://jsp511.app.n8n.cloud/webhook/59edaf6a-a263-4c6b-9a7e-eecf68144f80/chat`

If you need to change it, create Streamlit secrets (App settings → Secrets) with:
```toml
N8N_CHAT_WEBHOOK = "https://YOUR-N8N-DOMAIN/webhook/YOUR-CHAT-WEBHOOK-PATH/chat"
```

## Important checks
- In n8n, ensure the Chat Trigger workflow is active/published and its public chat endpoint is available.
- The n8n Chat Trigger should be configured to allow the website origin if your n8n version exposes an allowed-origins/CORS setting. For a public website, configure only the intended site origins where possible.
- The embedded widget loads `@n8n/chat` and its stylesheet from jsDelivr, so the deployed page needs internet access.
- This project embeds the supplied chat endpoint; it does not independently test the live n8n workflow.
- Enquiry data is not automatically stored in a CRM or Google Sheet unless you add those nodes in n8n.
- Prices are shown exactly as supplied. Confirm final project scope, taxes, integrations and delivery details with SRAIAGentStudio before accepting orders.
