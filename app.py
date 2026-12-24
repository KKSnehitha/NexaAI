
import streamlit as st
import requests
import json

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="NexaAI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://localhost:1234/v1/chat/completions"
MODEL = "qwen2.5-coder-1.5b-instruct"


# =====================================
# CUSTOM CSS
# =====================================

st.markdown("""
<style>

.stApp {
    background: #0b1120;
    color: #e5e7eb;
}

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}

/* Hide Deploy button and menu */
[data-testid="stDeployButton"] {
    display: none !important;
}

#MainMenu {
    display: none !important;
}

footer {
    visibility: hidden;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263449;
}

/* Header */
.nexa-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #a78bfa;
    margin-bottom: 5px;
}

.nexa-subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 16px;
}

.nexa-status {
    text-align: center;
    color: #6ee7b7;
    font-size: 12px;
    letter-spacing: 1px;
    margin-top: 12px;
    margin-bottom: 40px;
}

/* Welcome cards */
.feature-card {
    background: linear-gradient(145deg, #17243a, #131c2d);
    border: 1px solid #2b3b55;
    border-radius: 15px;
    padding: 22px 15px;
    text-align: center;
    min-height: 125px;
}

.feature-card h3 {
    color: #c4b5fd;
    font-size: 17px;
}

.feature-card p {
    color: #94a3b8;
    font-size: 13px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #172235;
    border: 1px solid #2a3b55;
    border-radius: 16px;
    padding: 15px;
    margin-bottom: 14px;
}

/* Chat input */
[data-testid="stChatInput"] {
    border: 1px solid #3b4c67;
    border-radius: 16px;
    background: #111c30;
}

/* Buttons */
.stButton > button {
    background: #253650;
    color: white;
    border: 1px solid #405675;
    border-radius: 10px;
    padding: 9px 15px;
}

.stButton > button:hover {
    background: #344b70;
    border-color: #818cf8;
    color: white;
}

hr {
    border-color: #293750;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# SESSION STATE
# =====================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.markdown("## ✨ NexaAI")
    st.caption("Your personal AI workspace")

    st.divider()

    if st.button("＋ New Chat", use_container_width=True):

        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.markdown("### ⚙️ Model Details")

    st.markdown("**Model**")
    st.caption("Qwen2.5 Coder 1.5B")

    st.markdown("**Inference Engine**")
    st.caption("LM Studio")

    st.markdown("**Processing**")
    st.caption("Local inference")

    st.divider()

    st.markdown("### 🔒 Privacy")

    st.caption(
        "Your conversations are processed locally "
        "on your computer. No cloud API is used."
    )

    st.divider()

    st.caption("NexaAI | Python + Streamlit + Qwen2.5")


# =====================================
# MAIN HEADER
# =====================================

st.markdown("""
<div class="nexa-title">✨ NexaAI</div>

<div class="nexa-subtitle">
    Your ideas. Your intelligence. Powered locally.
</div>

<div class="nexa-status">
    ● PRIVATE AI &nbsp; | &nbsp; RUNNING LOCALLY
</div>
""", unsafe_allow_html=True)


# =====================================
# CHAT INTERFACE
# Runs independently using a fragment
# =====================================

@st.fragment
def chat_interface():

    # Stable welcome area
    welcome_area = st.empty()

    # Show welcome screen only for a new chat
    if not st.session_state.messages:

        with welcome_area.container():

            st.markdown("""
            <h3 style="text-align:center;color:#e2e8f0;">
                What can I help you with today?
            </h3>
            <br>
            """, unsafe_allow_html=True)

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown("""
                <div class="feature-card">
                    <h3>💡 Learn</h3>
                    <p>Understand concepts and explore ideas.</p>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown("""
                <div class="feature-card">
                    <h3>💻 Code</h3>
                    <p>Explore programming and solve problems.</p>
                </div>
                """, unsafe_allow_html=True)

            with col3:
                st.markdown("""
                <div class="feature-card">
                    <h3>🚀 Create</h3>
                    <p>Brainstorm ideas and get creative.</p>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

    else:

        welcome_area.empty()

    # =================================
    # CHAT HISTORY
    # =================================

    chat_area = st.container()

    with chat_area:

        for message in st.session_state.messages:

            avatar = (
                "🧑‍💻" if message["role"] == "user"
                else "✨"
            )

            with st.chat_message(
                message["role"],
                avatar=avatar
            ):
                st.markdown(message["content"])

    # =================================
    # CHAT INPUT
    # =================================

    prompt = st.chat_input("Message NexaAI...")

    if not prompt:
        return

    # Remove welcome screen
    welcome_area.empty()

    # Save new question
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # =================================
    # DISPLAY NEW USER MESSAGE
    # =================================

    with chat_area:

        with st.chat_message("user", avatar="🧑‍💻"):
            st.markdown(prompt)

        # =================================
        # GENERATE ASSISTANT RESPONSE
        # =================================

        with st.chat_message("assistant", avatar="✨"):

            placeholder = st.empty()
            answer = ""

            try:

                with requests.post(
                    API_URL,
                    json={
                        "model": MODEL,
                        "messages": st.session_state.messages,
                        "temperature": 0.7,
                        "max_tokens": 300,
                        "stream": True
                    },
                    stream=True,
                    timeout=(10, 300)
                ) as response:

                    response.raise_for_status()

                    for line in response.iter_lines():

                        if not line:
                            continue

                        if isinstance(line, bytes):
                            line = line.decode("utf-8")

                        if not line.startswith("data: "):
                            continue

                        data = line[6:]

                        if data == "[DONE]":
                            break

                        chunk = json.loads(data)

                        content = (
                            chunk.get("choices", [{}])[0]
                            .get("delta", {})
                            .get("content", "")
                        )

                        if content:

                            answer += content

                            # Stream response word by word
                            placeholder.markdown(
                                answer + " ▌"
                            )

                # =================================
                # SAVE COMPLETED RESPONSE
                # =================================

                if answer:

                    placeholder.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                else:

                    placeholder.warning(
                        "No response received from the model."
                    )

                    st.session_state.messages.pop()

            except requests.exceptions.ConnectionError:

                placeholder.error(
                    "Cannot connect to LM Studio. "
                    "Please start the local server."
                )

                st.session_state.messages.pop()

            except requests.exceptions.Timeout:

                placeholder.error(
                    "Request timed out. Please try again."
                )

                st.session_state.messages.pop()

            except requests.exceptions.HTTPError as e:

                placeholder.error(
                    f"LM Studio returned an error: {e}"
                )

                st.session_state.messages.pop()

            except Exception as e:

                placeholder.error(
                    f"Something went wrong: {e}"
                )

                st.session_state.messages.pop()


# =====================================
# RUN CHAT INTERFACE
# =====================================

chat_interface()
