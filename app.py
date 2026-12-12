from pathlib import Path
import json
import requests
import streamlit as st

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
CONFIG = ROOT / "SR_AI_Agent_Studio_Agents.json"
WEBHOOK_URL = "https://jsp511.app.n8n.cloud/webhook/sr-agent-studio-enquiry"

st.set_page_config(
    page_title="SR AI Agent Studio | Smart AI Agents for Small Businesses",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- Design ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800;900&family=Noto+Sans+Telugu:wght@400;500;600;700;800&display=swap');
:root { --navy:#071a3a; --blue:#1769ff; --cyan:#38c8ff; --ink:#10213e; --muted:#65748b; }
html, body, [class*="css"] { font-family:'DM Sans','Noto Sans Telugu',sans-serif; }
.stApp { background:linear-gradient(180deg,#f5f9ff 0%,#ffffff 48%,#f3f8ff 100%); color:var(--ink); }
.block-container { max-width:1180px; padding-top:1.1rem; padding-bottom:3rem; }
#MainMenu, footer, header {visibility:hidden;}
div[data-testid="stForm"] { background:white; border:1px solid #dce8fb; padding:1.2rem; border-radius:20px; box-shadow:0 14px 40px #123b7610; }
.hero { background:radial-gradient(circle at 85% 20%,#2d8bff 0,#1554c8 25%,#0a2c69 58%,#071a3a 100%); padding:3.5rem 3rem; border-radius:28px; color:white; box-shadow:0 22px 55px #123e8030; position:relative; overflow:hidden; }
.hero:after {content:'✦'; position:absolute; right:7%; top:8%; font-size:7rem; color:#ffffff18;}
.eyebrow { color:#a8dcff; font-size:.83rem; letter-spacing:2px; font-weight:800; text-transform:uppercase; }
.hero h1 {font-size:clamp(2.8rem,6vw,5.3rem); line-height:1.02; font-weight:900; letter-spacing:-2px; margin:.65rem 0 1rem; color:white;}
.hero p {font-size:1.08rem; color:#e1efff; max-width:760px; line-height:1.8;}
.pill {display:inline-block; background:#ffffff18; border:1px solid #ffffff35; border-radius:30px; padding:.45rem .85rem; margin:.25rem .25rem .1rem 0; color:#eff7ff; font-size:.82rem;}
.section-kicker {color:#1769ff; font-weight:800; letter-spacing:1.8px; font-size:.78rem; text-transform:uppercase;}
.section-title {font-size:2rem; font-weight:900; color:#0a2045; margin:.2rem 0 .5rem;}
.section-sub {color:#63738b; line-height:1.75; font-size:1rem;}
.feature-card {background:white; border:1px solid #e0eafb; border-radius:18px; padding:1.2rem; min-height:150px; box-shadow:0 8px 24px #0b3a7510;}
.feature-card h3 {color:#102b55; font-size:1.08rem; margin:.35rem 0;}
.feature-card p {color:#63738b; font-size:.92rem; line-height:1.65; margin:0;}
.testimonial {background:white; border:1px solid #e0eafb; border-radius:20px; padding:1.1rem; box-shadow:0 10px 28px #0b3a7510; height:100%;}
.testimonial img {width:100%; border-radius:14px; aspect-ratio:16/9; object-fit:cover; background:#eaf2ff;}
.quote {color:#253b5b; font-size:.95rem; line-height:1.75; margin:.75rem 0;}
.person {font-weight:800; color:#102b55;}
.role {font-size:.82rem; color:#6b7c94;}
.blue-band {background:linear-gradient(110deg,#0b2a60,#1769ff); color:white; padding:1.8rem 2rem; border-radius:22px;}
.blue-band h2 {color:white; font-size:1.6rem; margin:0 0 .4rem;}
.blue-band p {color:#e0edff; margin:0; line-height:1.7;}
.stButton>button, div[data-testid="stFormSubmitButton"]>button {background:linear-gradient(90deg,#1769ff,#078ce8); color:white; border:0; border-radius:12px; font-weight:800; padding:.65rem 1.2rem;}
.stButton>button:hover, div[data-testid="stFormSubmitButton"]>button:hover {background:#0a4ec5; color:white; border:0;}
.small-note {color:#77869b; font-size:.8rem;}
hr {border-color:#e4edfa;}
</style>
""", unsafe_allow_html=True)

def section_heading(kicker, title, subtitle):
    st.markdown(f'<div class="section-kicker">{kicker}</div><div class="section-title">{title}</div><div class="section-sub">{subtitle}</div>', unsafe_allow_html=True)

def load_agents():
    try:
        with open(CONFIG, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("agents", [])
    except Exception:
        return []

# ---------- Hero ----------
st.markdown("""
<div class="hero">
  <div class="eyebrow">SMART AUTOMATION • HUMAN-CENTRED SERVICE</div>
  <h1>SR AI Agent Studio</h1>
  <p><b>AI Agents that help small businesses grow.</b><br>
  మీ చిన్న వ్యాపారానికి 24/7 enquiries, customer support, bookings & follow-ups — ఒకే smart AI assistant ద్వారా.</p>
  <span class="pill">24/7 Customer Enquiries</span><span class="pill">Lead Capture</span>
  <span class="pill">Appointments & Orders</span><span class="pill">Smart Follow-ups</span>
</div>
""", unsafe_allow_html=True)

st.write("")
m1, m2, m3, m4 = st.columns(4)
for col, big, small in [
    (m1,"24/7","Always-on support"),
    (m2,"Less Manual Work","తక్కువ మాన్యువల్ పని"),
    (m3,"Faster Replies","త్వరిత సమాధానాలు"),
    (m4,"More Leads","మరిన్ని enquiries"),
]:
    with col:
        st.markdown(f'<div class="feature-card"><div style="font-size:1.35rem;font-weight:900;color:#1769ff">{big}</div><p>{small}</p></div>', unsafe_allow_html=True)

st.write("")
section_heading("WHAT WE BUILD", "One AI Studio. Many Small Businesses.", "మీ బిజినెస్ ఏదైనా — customer conversations, enquiries, bookings, orders మరియు follow-ups ను సులభంగా ఆటోమేట్ చేయడానికి AI agents.")
st.write("")
features = [
    ("💬","Enquiry & Lead Agent","Customer details collect చేసి, అవసరాన్ని అర్థం చేసుకుని మీ team కి పంపిస్తుంది."),
    ("📅","Booking Agent","Appointments, visits, consultations కోసం booking requests తీసుకుంటుంది."),
    ("🛍️","Product & Order Agent","Products, services, availability, order questions కి సమాధానాలు ఇస్తుంది."),
    ("🔁","Follow-up Agent","కొత్త leads కి timely follow-ups మరియు reminders పంపే workflow."),
    ("⭐","Feedback & FAQ Agent","Common questions answer చేసి, customer feedback సేకరిస్తుంది."),
    ("🌐","Telugu + English Agent","మీ customers కి నచ్చిన భాషలో సహజంగా మాట్లాడుతుంది."),
]
cols = st.columns(3)
for i, (emoji, title, desc) in enumerate(features):
    with cols[i % 3]:
        st.markdown(f'<div class="feature-card"><div style="font-size:1.7rem">{emoji}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
    if i % 3 == 2:
        st.write("")

st.write("")
section_heading("BUILT FOR EVERYDAY BUSINESS", "AI Agents for 5 Small-Business Types", "ప్రతి చిన్న వ్యాపారానికి ఒకే రకమైన అవసరాలు ఉండవు. అందుకే మీ business workflow కి తగ్గట్టు agent ని configure చేస్తాము.")
businesses = [
    ("boutique.svg","Boutique & Fashion Stores","సైజులు, ధరలు, కొత్త collections, product enquiries మరియు store visits కోసం."),
    ("salon.svg","Beauty Salons & Spas","Service details, appointment requests, timings మరియు reminders కోసం."),
    ("bakery.svg","Bakeries & Home Food","Menu enquiries, custom cake orders, pickup details మరియు order updates కోసం."),
    ("gym.svg","Gyms & Fitness Studios","Trial sessions, membership enquiries, class schedules మరియు lead follow-ups కోసం."),
    ("realestate.svg","Real Estate & Local Services","Property/service enquiries, visit requests, customer details మరియు follow-ups కోసం."),
]
for start in range(0, len(businesses), 2):
    row = st.columns(2)
    for j, item in enumerate(businesses[start:start+2]):
        img, title, desc = item
        with row[j]:
            image_path = ASSETS / img

if image_path.is_file():
    st.image(str(image_path), use_container_width=True)
else:
    st.warning(f"Image not found: {img}")
    st.info("Please upload the assets folder to GitHub.")
    st.markdown(f"**{title}**")
    st.caption(desc)

st.write("")
section_heading("CUSTOMER STORIES", "Small-Business Success Stories", "క్రింద ఉన్నవి sample testimonial drafts మాత్రమే — design preview కోసం. నిజమైన customer feedback వచ్చిన తర్వాత వారి అనుమతితో replace చేయండి.")
testimonials = [
    ("boutique.svg","“Customer enquiries ని ఒకే చోట collect చేయడం చాలా easy అయింది. ఇప్పుడు product details అడిగిన వాళ్లను మిస్ అవ్వడం లేదు.”","Boutique Owner","Fashion Boutique"),
    ("salon.svg","“Appointments గురించి మళ్లీ మళ్లీ phone calls చేయాల్సిన పని తగ్గింది. Customers కి timings & services త్వరగా తెలుస్తున్నాయి.”","Salon Manager","Beauty Salon"),
    ("bakery.svg","“Custom cake enquiries లో flavour, date, size details ముందుగానే collect అవుతున్నాయి. Orders manage చేయడం సులభమైంది.”","Home Baker","Home Bakery"),
    ("gym.svg","“Trial session కోసం వచ్చే leads వివరాలు వెంటనే వస్తున్నాయి. Interested customers ని timely గా contact చేయగలుగుతున్నాం.”","Fitness Studio Owner","Gym & Fitness"),
    ("realestate.svg","“Property enquiries, budget మరియు visit preference collect అవ్వడంతో follow-up process మరింత organised అయింది.”","Property Consultant","Real Estate"),
]
tcols = st.columns(5)
for i, (img, quote, person, role) in enumerate(testimonials):
    with tcols[i]:
        st.markdown(f'<div class="testimonial"><img src="assets/{img}"><div class="quote">{quote}</div><div class="person">{person}</div><div class="role">{role}</div></div>', unsafe_allow_html=True)
st.markdown('<p class="small-note">Note: ఇవి illustrative sample quotes మాత్రమే; verified customer reviews గా చూపించవద్దు.</p>', unsafe_allow_html=True)

st.write("")
st.markdown("""
<div class="blue-band">
  <h2>Ready to give your business a smart AI assistant?</h2>
  <p>మీ business details share చేయండి. మీ అవసరానికి సరిపోయే AI agent workflow గురించి మా team మీతో మాట్లాడుతుంది.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
section_heading("ENQUIRY AGENT", "Tell Us About Your Business", "ఈ form ద్వారా మీ enquiry మా n8n workflow కి పంపబడుతుంది. Please enter accurate contact details.")
with st.form("sr_ai_agent_studio_enquiry", clear_on_submit=False):
    c1, c2 = st.columns(2)
    with c1:
        name = st.text_input("Your Name / మీ పేరు *")
        phone = st.text_input("Phone Number / మొబైల్ నంబర్ *", placeholder="10-digit mobile number")
        email = st.text_input("Email Address / ఇమెయిల్")
        business_name = st.text_input("Business Name / బిజినెస్ పేరు")
    with c2:
        business_type = st.selectbox("Business Type / వ్యాపార రకం", ["Boutique / Fashion", "Salon / Spa", "Bakery / Food", "Gym / Fitness", "Real Estate", "Retail / Shop", "Education / Coaching", "Clinic / Healthcare", "Other"])
        agent_needed = st.selectbox("Which AI Agent do you need? / ఏజెంట్ అవసరం?", ["Enquiry & Lead Agent", "Customer Support / FAQ Agent", "Appointment / Booking Agent", "Order & Product Agent", "Follow-up & Reminder Agent", "Complete Business AI Assistant", "Not Sure - Recommend for Me"])
        language = st.selectbox("Preferred Language / భాష", ["Telugu + English", "Telugu", "English"])
        budget = st.selectbox("Approximate Budget / బడ్జెట్", ["Not decided yet", "Below ₹5,000", "₹5,000 - ₹15,000", "₹15,000 - ₹30,000", "₹30,000+"])
    requirement = st.text_area("What do you want your AI agent to do? / మీకు ఏ విధమైన AI agent కావాలి? *", placeholder="Example: Customer enquiries collect చేయాలి, appointments book చేయాలి, WhatsApp లో follow-up చేయాలి...")
    preferred_time = st.selectbox("Best Time to Contact / సంప్రదించడానికి సమయం", ["Any time", "Morning", "Afternoon", "Evening"])
    submitted = st.form_submit_button("Send Enquiry / Enquiry పంపండి", use_container_width=True)

if submitted:
    digits = "".join(ch for ch in phone if ch.isdigit())
    if not name.strip() or not phone.strip() or not requirement.strip():
        st.error("Please fill Name, Phone Number and Requirement. / పేరు, ఫోన్ నంబర్, అవసరం తప్పనిసరిగా ఇవ్వండి.")
    elif len(digits) < 10 or len(digits) > 15:
        st.error("Please enter a valid phone number (10–15 digits). / సరైన ఫోన్ నంబర్ ఇవ్వండి.")
    else:
        payload = {
            "source": "SR AI Agent Studio Website",
            "name": name.strip(),
            "phone": phone.strip(),
            "email": email.strip(),
            "businessName": business_name.strip(),
            "businessType": business_type,
            "agentNeeded": agent_needed,
            "requirement": requirement.strip(),
            "budget": budget,
            "preferredContactTime": preferred_time,
            "language": language,
        }
        try:
            response = requests.post(
                WEBHOOK_URL,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=25,
            )
            if 200 <= response.status_code < 300:
                st.success("Thank you! Your enquiry was submitted successfully. / ధన్యవాదాలు! మీ enquiry విజయవంతంగా పంపబడింది.")
            else:
                st.error(f"Enquiry could not be submitted. Server returned HTTP {response.status_code}. Please try again or contact us directly.")
                with st.expander("Technical details"):
                    st.code(response.text[:1500])
        except requests.RequestException as exc:
            st.error("Could not connect to the enquiry service. Please check your internet connection and try again.")
            with st.expander("Technical details"):
                st.code(str(exc))

st.write("")
st.markdown("---")
st.markdown("<div style='text-align:center;color:#6b7c94'>© 2026 SR AI Agent Studio · Smart AI Agents for Small Businesses<br>చిన్న వ్యాపారాల అభివృద్ధికి స్మార్ట్ AI ఆటోమేషన్</div>", unsafe_allow_html=True)
