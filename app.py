import streamlit as st
from views import pages

st.set_page_config(page_title="UniAssist", page_icon="🎓", layout="wide")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
.stApp{background:#F5F7FB;font-family:'Inter',sans-serif}
.block-container{max-width:1100px;padding-top:4rem}
h1,h2,h3{font-family:'Inter',sans-serif;color:#0B2A4A;letter-spacing:-.02em}
[data-testid="stSidebar"]{background:#FFFFFF;border-right:1px solid #E1E7F0}
.hero{background:linear-gradient(120deg,#0B2A4A,#0B4F8A 65%,#1470B8);border-radius:18px;padding:38px 40px;margin-bottom:22px;box-shadow:0 10px 30px rgba(11,42,74,.22)}
.hero small{color:#F2C14E;font-weight:600;letter-spacing:.12em}
.hero h1{color:#fff;margin:6px 0;font-weight:800}.hero p{color:#DCE9F7;margin:0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.card{background:#fff;border:1px solid #E1E7F0;border-top:4px solid #0B4F8A;border-radius:14px;padding:18px;color:#4A5B70}
.card b{display:block;color:#0B2A4A;font-size:1.05rem;margin:8px 0 4px}.card span{font-size:1.7rem}
[data-testid="stMetric"]{background:#fff;border-radius:14px;box-shadow:0 3px 12px rgba(11,42,74,.07)}
[data-testid="stChatMessage"]{background:#fff;border:1px solid #E1E7F0;border-radius:16px;padding:16px}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]){background:#E5F0FB}
.stButton button{border-radius:999px;border:1px solid #C5D5EA;background:#fff}
.stButton button:hover{border-color:#0B4F8A;background:#EAF3FC}
</style>""", unsafe_allow_html=True)
st.logo("assets/logo.svg", size="large")
nav = st.navigation([st.Page(pages.dashboard, title="Dashboard", icon="🏠", default=True),
                     st.Page(pages.chat, title="Chatbot", icon="💬"),
                     st.Page(pages.knowledge, title="Knowledge base", icon="📚"),
                     st.Page(pages.analytics, title="Analytics", icon="📊"),
                     st.Page(pages.admin, title="Admin", icon="🔒"),
                     st.Page(pages.about, title="About", icon="ℹ️")])
st.session_state["threshold"] = st.sidebar.slider("Answer threshold", 0.1, 0.9,
                                                  st.session_state.get("threshold", 0.35), 0.05)
nav.run()
