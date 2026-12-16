import json
import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="SRAIAGentStudio | AI Agents for Small Businesses",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BLUE = "#155EEF"
DARK = "#102A56"
LIGHT = "#EFF6FF"
WEBHOOK_URL = st.secrets.get(
    "N8N_CHAT_WEBHOOK",
    "https://jsp511.app.n8n.cloud/webhook/59edaf6a-a263-4c6b-9a7e-eecf68144f80/chat"
)

with open("content.json", "r", encoding="utf-8") as f:
    content = json.load(f)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Noto+Sans+Telugu:wght@400;500;600;700&display=swap');
html, body, [class*="css"] {font-family: Inter, 'Noto Sans Telugu', sans-serif;}
.stApp {background: linear-gradient(180deg,#F7FAFF 0%,#FFFFFF 48%,#F3F8FF 100%);}
.block-container {padding-top:1.3rem; padding-bottom:3rem; max-width:1200px;}
#MainMenu, footer, header {visibility:hidden;}
.hero {background:linear-gradient(120deg,#0B2E68 0%,#155EEF 55%,#4B9BFF 100%); padding:3.2rem 3rem; border-radius:28px; color:white; box-shadow:0 18px 45px rgba(21,94,239,.18);}
.hero h1 {font-size:clamp(2.4rem,6vw,4.6rem); line-height:1.05; letter-spacing:-2px; font-weight:900; margin:0 0 1rem 0;}
.hero p {font-size:1.12rem; line-height:1.8; color:#EAF2FF; max-width:760px;}
.pill {display:inline-block; padding:7px 13px; border-radius:99px; background:rgba(255,255,255,.16); border:1px solid rgba(255,255,255,.28); font-size:.86rem; font-weight:700;}
.section-title {font-size:2rem; color:#102A56; font-weight:850; letter-spacing:-.7px; margin:1.4rem 0 .25rem;}
.section-sub {color:#526581; margin-bottom:1.25rem;}
.service-card {height:100%; border:1px solid #DCE8FA; border-radius:20px; background:white; padding:1.25rem; box-shadow:0 8px 24px rgba(16,42,86,.055);}
.service-card h3 {color:#102A56; font-size:1.12rem; margin:.25rem 0 .5rem;}
.price {color:#155EEF; font-weight:850; font-size:1.55rem;}
.mini {color:#526581; font-size:.94rem; line-height:1.6;}
.biz-wrap {display:flex; gap:16px; overflow-x:auto; padding:6px 2px 18px; scroll-snap-type:x mandatory;}
.biz-card {flex:0 0 235px; background:white; border:1px solid #DCE8FA; border-radius:18px; overflow:hidden; scroll-snap-align:start; box-shadow:0 8px 24px rgba(16,42,86,.06);}
.biz-card img {width:100%; height:145px; object-fit:cover; display:block; background:#EAF2FF;}
.biz-card div {padding:14px;}
.biz-card b {color:#102A56; font-size:1rem;}
.biz-card p {color:#526581; font-size:.88rem; line-height:1.5; margin:.4rem 0 0;}
.info-box {background:#EFF6FF; border:1px solid #D7E6FF; border-radius:18px; padding:1.2rem 1.35rem; color:#183B70;}
.stButton>button {background:#155EEF; color:white; border:0; border-radius:12px; font-weight:700; padding:.65rem 1.2rem;}
.stButton>button:hover {background:#0B46C5; color:white;}
a {color:#155EEF;}
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="hero">
  <span class="pill">AI AGENTS • SMART AUTOMATION • SMALL BUSINESS</span>
  <h1>SRAIAGentStudio</h1>
  <p><b>Smarter business starts here.</b><br>
  మీ చిన్న బిజినెస్‌ను మరింత సులభంగా, వేగంగా నిర్వహించడానికి AI Agents మరియు Automation.
  Customer enquiries, lead follow-ups, voice support మరియు social media పనులకు స్మార్ట్ సహాయం.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title">Our AI Agent Services | మా సేవలు</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Choose the support your business needs. మీ బిజినెస్‌కు సరిపోయే AI సేవను ఎంచుకోండి.</div>', unsafe_allow_html=True)

services = content["services"]
cols = st.columns(3, gap="medium")
for i, service in enumerate(services):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="service-card">
          <div style="font-size:2rem">{service['icon']}</div>
          <h3>{service['name']}</h3>
          <div class="price">{service['price']}</div>
          <p class="mini">{service['description']}</p>
          <p class="mini"><b>తెలుగు:</b> {service['telugu']}</p>
        </div>
        """, unsafe_allow_html=True)
    if i % 3 == 2 and i != len(services)-1:
        cols = st.columns(3, gap="medium")

st.markdown('<div class="section-title">How AI Agents Help Small Businesses</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">చిన్న వ్యాపారాలకు AI Agents ఎలా ఉపయోగపడతాయి?</div>', unsafe_allow_html=True)
benefit_cols = st.columns(3)
benefits = content["benefits"]
for i, benefit in enumerate(benefits):
    with benefit_cols[i % 3]:
        st.markdown(f"""
        <div class="info-box" style="min-height:145px;margin-bottom:12px">
        <b>{benefit['title']}</b><br><span class="mini">{benefit['detail']}</span><br>
        <span class="mini"><b>{benefit['telugu']}</b></span>
        </div>""", unsafe_allow_html=True)

st.markdown('<div class="section-title">Five Business Examples | ఐదు బిజినెస్ ఉదాహరణలు</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Swipe horizontally to explore how AI can support different businesses. కారోసెల్‌ను పక్కకు స్క్రోల్ చేయండి.</div>', unsafe_allow_html=True)
cards = []
for item in content["business_examples"]:
    img = item["image"]
    cards.append(f"""<div class="biz-card"><img src="{img}" alt="{item['name']} illustration"><div><b>{item['name']}</b><p>{item['description']}<br><b>తెలుగు:</b> {item['telugu']}</p></div></div>""")
st.markdown('<div class="biz-wrap">' + "".join(cards) + '</div>', unsafe_allow_html=True)

st.markdown('<div class="section-title">Talk to Our Enquiry Agent | మా ఎంక్వైరీ ఏజెంట్‌తో మాట్లాడండి</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Ask about services, pricing, and the best AI solution for your business. మీ సేవలు, ధరలు మరియు మీ బిజినెస్‌కు సరిపోయే AI solution గురించి అడగండి.</div>', unsafe_allow_html=True)

chat_html = f"""
<!DOCTYPE html><html><head>
<link href="https://cdn.jsdelivr.net/npm/@n8n/chat/dist/style.css" rel="stylesheet" />
<style>
html,body{{margin:0;padding:0;background:transparent;font-family:Inter,Arial,sans-serif;}}
:root{{--chat--color-primary:#155EEF;--chat--color-primary-shade-50:#0B46C5;--chat--color-primary-shade-100:#083A9E;--chat--window--width:100%;--chat--window--height:620px;}}
</style></head><body>
<div id="n8n-chat"></div>
<script type="module">
import {{ createChat }} from 'https://cdn.jsdelivr.net/npm/@n8n/chat/dist/chat.bundle.es.js';
createChat({{
  webhookUrl: {json.dumps(WEBHOOK_URL)},
  target: '#n8n-chat',
  mode: 'fullscreen',
  showWelcomeScreen: false,
  defaultLanguage: 'en',
  initialMessages: [
    'Welcome to SRAIAGentStudio! 👋',
    'నమస్కారం! మా AI Agent Services మరియు ధరల గురించి అడగండి.'
  ],
  i18n: {{
    en: {{
      title: 'SRAIAGentStudio Enquiry Assistant',
      subtitle: 'AI agents for your small business',
      footer: '',
      getStarted: 'Start conversation',
      inputPlaceholder: 'Ask about services, prices or your business...',
      closeButtonTooltip: 'Close chat'
    }}
  }}
}});
</script></body></html>
"""
components.html(chat_html, height=680, scrolling=True)

st.markdown("""
<div style="text-align:center;color:#71829B;font-size:.85rem;padding:1.5rem 0 0">
  © SRAIAGentStudio • AI Agents & Automation for Small Businesses<br>
  Final project scope, integrations and pricing are confirmed by the SRAIAGentStudio team.
</div>
""", unsafe_allow_html=True)
