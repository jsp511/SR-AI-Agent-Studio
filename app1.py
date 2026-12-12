from pathlib import Path
import requests
import streamlit as st

st.set_page_config(
    page_title="SR AI Agent Studio | Smart AI Agents for Small Businesses",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
DEFAULT_WEBHOOK_URL = "https://jsp511.app.n8n.cloud/webhook/sr-agent-studio-enquiry"
WEBHOOK_URL = st.secrets.get("WEBHOOK_URL", DEFAULT_WEBHOOK_URL)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800;900&family=Noto+Sans+Telugu:wght@400;500;600;700;800&display=swap');
:root { --navy:#071a3a; --blue:#1769ff; --ink:#10213e; }
html, body, [class*="css"] { font-family:'DM Sans','Noto Sans Telugu',sans-serif; }
.stApp { background:linear-gradient(180deg,#f5f9ff 0%,#fff 48%,#f3f8ff 100%); color:var(--ink); }
.block-container { max-width:1180px; padding-top:1.1rem; padding-bottom:3rem; }
#MainMenu, footer {visibility:hidden;}
div[data-testid="stForm"] { background:white; border:1px solid #dce8fb; padding:1.2rem; border-radius:20px; box-shadow:0 14px 40px #123b7610; }
.hero { background:radial-gradient(circle at 85% 20%,#2d8bff 0,#1554c8 25%,#0a2c69 58%,#071a3a 100%); padding:3.3rem 2.5rem; border-radius:28px; color:white; box-shadow:0 22px 55px #123e8030; position:relative; overflow:hidden; }
.eyebrow { color:#a8dcff; font-size:.83rem; letter-spacing:2px; font-weight:800; text-transform:uppercase; }
.hero h1 {font-size:clamp(2.5rem,6vw,5rem); line-height:1.04; font-weight:900; letter-spacing:-2px; margin:.65rem 0 1rem; color:white;}
.hero p {font-size:1.08rem; color:#e1efff; max-width:760px; line-height:1.8;}
.pill {display:inline-block; background:#ffffff18; border:1px solid #ffffff35; border-radius:30px; padding:.45rem .85rem; margin:.25rem; color:#eff7ff; font-size:.82rem;}
.section-kicker {color:#1769ff; font-weight:800; letter-spacing:1.8px; font-size:.78rem; text-transform:uppercase;}
.section-title {font-size:clamp(1.6rem,3vw,2rem); font-weight:900; color:#0a2045; margin:.2rem 0 .5rem;}
.section-sub {color:#63738b; line-height:1.75; font-size:1rem;}
.feature-card {background:white; border:1px solid #e0eafb; border-radius:18px; padding:1.2rem; min-height:145px; box-shadow:0 8px 24px #0b3a7510;}
.feature-card h3 {color:#102b55; font-size:1.08rem; margin:.35rem 0;}
.feature-card p {color:#63738b; font-size:.92rem; line-height:1.65; margin:0;}
.quote {color:#253b5b; font-size:.9rem; line-height:1.65; margin:.6rem 0;}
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


def heading(kicker, title, subtitle):
    st.markdown(
        f'<div class="section-kicker">{kicker}</div>'
        f'<div class="section-title">{title}</div>'
        f'<div class="section-sub">{subtitle}</div>',
        unsafe_allow_html=True,
    )


def show_image(filename, caption=None):
    path = ASSETS / filename
    if path.is_file():
        st.image(str(path), use_container_width=True, caption=caption)
    else:
        st.warning(f"Missing image: assets/{filename}. Upload the complete assets folder to GitHub.")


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
metrics = [
    ("24/7", "Always-on support"),
    ("Less Manual Work", "తక్కువ మాన్యువల్ పని"),
    ("Faster Replies", "త్వరిత సమాధానాలు"),
    ("More Leads", "మరిన్ని enquiries"),
]
metric_cols = st.columns(4)
for col, (big, small) in zip(metric_cols, metrics):
    with col:
        st.markdown(
            f'<div class="feature-card"><div style="font-size:1.35rem;font-weight:900;color:#1769ff">{big}</div><p>{small}</p></div>',
            unsafe_allow_html=True,
        )

st.write("")
heading("WHAT WE BUILD", "One AI Studio. Many Small Businesses.",
        "మీ బిజినెస్ ఏదైనా — customer conversations, enquiries, bookings, orders మరియు follow-ups ను సులభంగా ఆటోమేట్ చేయడానికి AI agents.")
features = [
    ("💬", "Enquiry & Lead Agent", "Customer details collect చేసి, అవసరాన్ని అర్థం చేసుకుని మీ team కి పంపిస్తుంది."),
    ("📅", "Booking Agent", "Appointments, visits, consultations కోసం booking requests తీసుకుంటుంది."),
    ("🛍️", "Product & Order Agent", "Products, services, availability, order questions కి సమాధానాలు ఇస్తుంది."),
    ("🔁", "Follow-up Agent", "కొత్త leads కి timely follow-ups మరియు reminders పంపే workflow."),
    ("⭐", "Feedback & FAQ Agent", "Common questions answer చేసి, customer feedback సేకరిస్తుంది."),
    ("🌐", "Telugu + English Agent", "మీ customers కి నచ్చిన భాషలో సహజంగా మాట్లాడుతుంది."),
]
feature_cols = st.columns(3)
for i, (emoji, title, desc) in enumerate(features):
    with feature_cols[i % 3]:
        st.markdown(f'<div class="feature-card"><div style="font-size:1.7rem">{emoji}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)

st.write("")
heading("BUILT FOR EVERYDAY BUSINESS", "AI Agents for 5 Small-Business Types",
        "ప్రతి చిన్న వ్యాపారానికి ఒకే రకమైన అవసరాలు ఉండవు. అందుకే మీ business workflow కి తగ్గట్టు agent ని configure చేస్తాము.")
businesses = [
    ("boutique.png", "Boutique & Fashion Stores", "సైజులు, ధరలు, కొత్త collections, product enquiries మరియు store visits కోసం."),
    ("salon.png", "Beauty Salons & Spas", "Service details, appointment requests, timings మరియు reminders కోసం."),
    ("bakery.png", "Bakeries & Home Food", "Menu enquiries, custom cake orders, pickup details మరియు order updates కోసం."),
    ("gym.png", "Gyms & Fitness Studios", "Trial sessions, membership enquiries, class schedules మరియు lead follow-ups కోసం."),
    ("realestate.png", "Real Estate & Local Services", "Property/service enquiries, visit requests, customer details మరియు follow-ups కోసం."),
]
for start in range(0, len(businesses), 2):
    row = st.columns(2)
    for col, (img, title, desc) in zip(row, businesses[start:start+2]):
        with col:
            show_image(img, caption=title)
            st.caption(desc)

st.write("")
heading("CUSTOMER STORIES", "Sample Customer Stories",
        "క్రింద ఉన్నవి design preview కోసం రాసిన sample testimonials మాత్రమే. నిజమైన customer feedback వచ్చిన తర్వాత వారి అనుమతితో replace చేయండి.")
testimonials = [
    ("boutique.png", "“Customer enquiries ని ఒకే చోట collect చేయడం easy అయింది.”", "Boutique Owner", "Fashion Boutique"),
    ("salon.png", "“Appointments గురించి repeated calls చేయాల్సిన పని తగ్గింది.”", "Salon Manager", "Beauty Salon"),
    ("bakery.png", "“Custom order details ముందుగానే collect అవుతున్నాయి.”", "Home Baker", "Home Bakery"),
    ("gym.png", "“Trial session leads ని timely గా contact చేయగలుగుతున్నాం.”", "Fitness Studio Owner", "Gym & Fitness"),
    ("realestate.png", "“Property enquiries, budget మరియు visit preference organised గా వస్తున్నాయి.”", "Property Consultant", "Real Estate"),
]
testimonial_cols = st.columns(5)
for col, (img, quote, person, role) in zip(testimonial_cols, testimonials):
    with col:
        with st.container(border=True):
            show_image(img)
            st.markdown(f'<div class="quote">{quote}</div><div class="person">{person}</div><div class="role">{role}</div>', unsafe_allow_html=True)
st.markdown('<p class="small-note">Note: ఇవి illustrative sample quotes మాత్రమే; verified customer reviews గా చూపించవద్దు.</p>', unsafe_allow_html=True)

st.write("")
st.markdown("""
<div class="blue-band">
  <h2>Ready to give your business a smart AI assistant?</h2>
  <p>మీ business details share చేయండి. మీ అవసరానికి సరిపోయే AI agent workflow గురించి మా team మీతో మాట్లాడుతుంది.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
heading("ENQUIRY AGENT", "Tell Us About Your Business",
        "ఈ form ద్వారా మీ enquiry మా n8n workflow కి పంపబడుతుంది. Please enter accurate contact details.")
with st.form("sr_ai_agent_studio_enquiry", clear_on_submit=False):
    c1, c2 = st.columns(2)
    with c1:
        name = st.text_input("Your Name / మీ పేరు *")
        phone = st.text_input("Phone Number / మొబైల్ నంబర్ *", placeholder="10-digit mobile number")
        email = st.text_input("Email Address / ఇమెయిల్")
        business_name = st.text_input("Business Name / బిజినెస్ పేరు")
    with c2:
        business_type = st.selectbox("Business Type / వ్యాపార రకం", [
            "Boutique / Fashion", "Salon / Spa", "Bakery / Food", "Gym / Fitness",
            "Real Estate", "Retail / Shop", "Education / Coaching", "Clinic / Healthcare", "Other"
        ])
        agent_needed = st.selectbox("Which AI Agent do you need? / ఏజెంట్ అవసరం?", [
            "Enquiry & Lead Agent", "Customer Support / FAQ Agent", "Appointment / Booking Agent",
            "Order & Product Agent", "Follow-up & Reminder Agent", "Complete Business AI Assistant",
            "Not Sure - Recommend for Me"
        ])
        language = st.selectbox("Preferred Language / భాష", ["Telugu + English", "Telugu", "English"])
        budget = st.selectbox("Approximate Budget / బడ్జెట్", [
            "Not decided yet", "Below ₹5,000", "₹5,000 - ₹15,000", "₹15,000 - ₹30,000", "₹30,000+"
        ])
    requirement = st.text_area("What do you want your AI agent to do? / మీకు ఏ విధమైన AI agent కావాలి? *",
                               placeholder="Example: Customer enquiries collect చేయాలి, appointments book చేయాలి...")
    preferred_time = st.selectbox("Best Time to Contact / సంప్రదించడానికి సమయం",
                                  ["Any time", "Morning", "Afternoon", "Evening"])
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
                st.error(f"Enquiry could not be submitted. Server returned HTTP {response.status_code}.")
                with st.expander("Technical details"):
                    st.code(response.text[:1500] or "Empty server response.")
        except requests.RequestException as exc:
            st.error("Could not connect to the enquiry service. Please check your connection and try again.")
            with st.expander("Technical details"):
                st.code(str(exc))

st.write("")
st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:#6b7c94'>© 2026 SR AI Agent Studio · Smart AI Agents for Small Businesses<br>"
    "చిన్న వ్యాపారాల అభివృద్ధికి స్మార్ట్ AI ఆటోమేషన్</div>",
    unsafe_allow_html=True,
)
