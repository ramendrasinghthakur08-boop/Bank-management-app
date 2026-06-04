import json
import random
import string
import streamlit as st
from pathlib import Path

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NovaBanK",
    page_icon="🏦",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* Background */
.stApp { background: linear-gradient(135deg, #0f0c29, #302b63, #24243e); }

/* Cards */
.card {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 16px;
    padding: 2rem;
    margin-bottom: 1.5rem;
    backdrop-filter: blur(12px);
}

/* Title */
.bank-title {
    font-size: 2.6rem;
    font-weight: 700;
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align: center;
    margin-bottom: 0;
}
.bank-sub {
    text-align: center;
    color: rgba(255,255,255,0.45);
    font-size: 0.9rem;
    margin-top: 0.25rem;
    margin-bottom: 2rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
}

/* Section headers */
.section-header {
    font-size: 1.15rem;
    font-weight: 600;
    color: #a78bfa;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* Balance chip */
.balance-chip {
    display: inline-block;
    background: linear-gradient(135deg, #6d28d9, #2563eb);
    color: white;
    border-radius: 999px;
    padding: 0.35rem 1.1rem;
    font-size: 1.3rem;
    font-weight: 700;
    letter-spacing: 0.03em;
}

/* Detail row */
.detail-row {
    display: flex;
    justify-content: space-between;
    padding: 0.55rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.07);
    color: rgba(255,255,255,0.85);
    font-size: 0.92rem;
}
.detail-label { color: rgba(255,255,255,0.45); font-size: 0.82rem; text-transform: uppercase; letter-spacing: 0.07em; }

/* Streamlit widget overrides */
div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input {
    background: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.18) !important;
    border-radius: 10px !important;
    color: white !important;
    font-family: 'Inter', sans-serif !important;
}
div[data-testid="stTextInput"] input:focus,
div[data-testid="stNumberInput"] input:focus {
    border-color: #a78bfa !important;
    box-shadow: 0 0 0 2px rgba(167,139,250,0.3) !important;
}

label { color: rgba(255,255,255,0.7) !important; font-size: 0.85rem !important; }

div[data-testid="stButton"] > button {
    width: 100%;
    background: linear-gradient(135deg, #7c3aed, #2563eb) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.6rem 1rem !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    transition: opacity 0.2s;
}
div[data-testid="stButton"] > button:hover { opacity: 0.88; }

/* Sidebar */
section[data-testid="stSidebar"] {
    background: rgba(15,12,41,0.85) !important;
    border-right: 1px solid rgba(255,255,255,0.08);
}
section[data-testid="stSidebar"] * { color: rgba(255,255,255,0.85) !important; }

/* Success / error banners */
div[data-testid="stAlert"] {
    border-radius: 10px !important;
}

/* Selectbox */
div[data-testid="stSelectbox"] > div > div {
    background: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.18) !important;
    border-radius: 10px !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# ── Data helpers ──────────────────────────────────────────────────────────────
DATABASE = "bank_database.json"

def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE) as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=2)

def generate_account():
    alpha = random.choices(string.ascii_uppercase, k=8)
    num = random.choices(string.digits, k=4)
    acc = alpha + num
    random.shuffle(acc)
    return "".join(acc)

def find_user(data, accno, pin):
    matches = [u for u in data if u["AccountNo."] == accno and u["pin"] == pin]
    return matches[0] if matches else None

# ── Session state ─────────────────────────────────────────────────────────────
if "data" not in st.session_state:
    st.session_state.data = load_data()

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<p class="bank-title">🏦 NovaBanK</p>', unsafe_allow_html=True)
st.markdown('<p class="bank-sub">Secure · Simple · Modern</p>', unsafe_allow_html=True)

# ── Sidebar nav ───────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### Navigation")
    page = st.selectbox(
        "Choose action",
        ["Create Account", "Deposit", "Withdraw", "Account Details", "Update Details", "Delete Account"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown(f"<small style='color:rgba(255,255,255,0.3)'>Total accounts: {len(st.session_state.data)}</small>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# Pages
# ═══════════════════════════════════════════════════════════════════════════════

# ── 1. Create Account ─────────────────────────────────────────────────────────
if page == "Create Account":
    st.markdown('<div class="card"><div class="section-header">✨ Open New Account</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
    with col2:
        age = st.number_input("Age", min_value=0, max_value=120, step=1)
        pin = st.text_input("4-digit PIN", type="password", max_chars=4)

    if st.button("Create Account"):
        if not all([name, email, pin]):
            st.error("Please fill in all fields.")
        elif age < 12:
            st.error("Minimum age to open an account is 12.")
        elif len(pin) != 4 or not pin.isdigit():
            st.error("PIN must be exactly 4 digits.")
        else:
            acc_no = generate_account()
            new_user = {
                "name": name,
                "age": int(age),
                "email": email,
                "AccountNo.": acc_no,
                "pin": int(pin),
                "balance": 0
            }
            st.session_state.data.append(new_user)
            save_data(st.session_state.data)
            st.success("Account created successfully!")
            st.markdown(f"""
            <div style='background:rgba(109,40,217,0.25);border:1px solid #7c3aed;border-radius:12px;padding:1.2rem;margin-top:1rem'>
                <div style='color:rgba(255,255,255,0.5);font-size:0.78rem;text-transform:uppercase;letter-spacing:0.1em;margin-bottom:0.3rem'>Your Account Number</div>
                <div style='font-size:1.5rem;font-weight:700;color:#c4b5fd;letter-spacing:0.12em'>{acc_no}</div>
                <div style='color:rgba(255,255,255,0.45);font-size:0.8rem;margin-top:0.4rem'>Save this — you'll need it to log in.</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ── 2. Deposit ────────────────────────────────────────────────────────────────
elif page == "Deposit":
    st.markdown('<div class="card"><div class="section-header">💳 Deposit Money</div>', unsafe_allow_html=True)

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password", max_chars=4)
    amount = st.number_input("Amount (₹)", min_value=1, step=100)

    if st.button("Deposit"):
        if not accno or not pin:
            st.error("Please enter your account number and PIN.")
        else:
            user = find_user(st.session_state.data, accno, int(pin))
            if not user:
                st.error("Invalid account number or PIN.")
            elif amount <= 0:
                st.error("Enter a valid amount.")
            else:
                user["balance"] += amount
                save_data(st.session_state.data)
                st.success(f"₹{amount:,} deposited successfully.")
                st.markdown(f"""
                <div style='margin-top:0.8rem'>
                    <div style='color:rgba(255,255,255,0.45);font-size:0.8rem'>New Balance</div>
                    <span class='balance-chip'>₹{user['balance']:,}</span>
                </div>
                """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ── 3. Withdraw ───────────────────────────────────────────────────────────────
elif page == "Withdraw":
    st.markdown('<div class="card"><div class="section-header">💸 Withdraw Money</div>', unsafe_allow_html=True)

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password", max_chars=4)
    amount = st.number_input("Amount (₹)", min_value=1, step=100)

    if st.button("Withdraw"):
        if not accno or not pin:
            st.error("Please enter your account number and PIN.")
        else:
            user = find_user(st.session_state.data, accno, int(pin))
            if not user:
                st.error("Invalid account number or PIN.")
            elif amount > user["balance"]:
                st.error(f"Insufficient balance. Available: ₹{user['balance']:,}")
            else:
                user["balance"] -= amount
                save_data(st.session_state.data)
                st.success(f"₹{amount:,} withdrawn successfully.")
                st.markdown(f"""
                <div style='margin-top:0.8rem'>
                    <div style='color:rgba(255,255,255,0.45);font-size:0.8rem'>Remaining Balance</div>
                    <span class='balance-chip'>₹{user['balance']:,}</span>
                </div>
                """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ── 4. Account Details ────────────────────────────────────────────────────────
elif page == "Account Details":
    st.markdown('<div class="card"><div class="section-header">🔍 Account Details</div>', unsafe_allow_html=True)

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password", max_chars=4)

    if st.button("View Details"):
        if not accno or not pin:
            st.error("Please fill in all fields.")
        else:
            user = find_user(st.session_state.data, accno, int(pin))
            if not user:
                st.error("Invalid account number or PIN.")
            else:
                fields = [
                    ("👤 Name", user["name"]),
                    ("📅 Age", str(user["age"])),
                    ("📧 Email", user["email"]),
                    ("🔢 Account No.", user["AccountNo."]),
                ]
                for label, val in fields:
                    st.markdown(f"""
                    <div class='detail-row'>
                        <span class='detail-label'>{label}</span>
                        <span>{val}</span>
                    </div>
                    """, unsafe_allow_html=True)
                st.markdown(f"""
                <div style='margin-top:1.2rem;text-align:center'>
                    <div style='color:rgba(255,255,255,0.45);font-size:0.8rem;margin-bottom:0.4rem'>Current Balance</div>
                    <span class='balance-chip'>₹{user['balance']:,}</span>
                </div>
                """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ── 5. Update Details ─────────────────────────────────────────────────────────
elif page == "Update Details":
    st.markdown('<div class="card"><div class="section-header">✏️ Update Details</div>', unsafe_allow_html=True)

    accno = st.text_input("Account Number")
    pin = st.text_input("Current PIN", type="password", max_chars=4)

    if st.button("Load My Info"):
        if not accno or not pin:
            st.error("Enter account number and PIN first.")
        else:
            user = find_user(st.session_state.data, accno, int(pin))
            if not user:
                st.error("Invalid account number or PIN.")
            else:
                st.session_state["edit_user_accno"] = accno
                st.session_state["edit_user_pin"] = int(pin)
                st.success("Identity verified. Update the fields below.")

    if "edit_user_accno" in st.session_state:
        user = find_user(st.session_state.data, st.session_state["edit_user_accno"], st.session_state["edit_user_pin"])
        if user:
            st.markdown("<div style='margin-top:1rem'></div>", unsafe_allow_html=True)
            new_name = st.text_input("New Name", value=user["name"])
            new_email = st.text_input("New Email", value=user["email"])
            new_pin = st.text_input("New PIN (leave blank to keep)", type="password", max_chars=4)

            if st.button("Save Changes"):
                user["name"] = new_name if new_name else user["name"]
                user["email"] = new_email if new_email else user["email"]
                if new_pin:
                    if not new_pin.isdigit() or len(new_pin) != 4:
                        st.error("New PIN must be 4 digits.")
                        st.stop()
                    user["pin"] = int(new_pin)
                    del st.session_state["edit_user_accno"]
                    del st.session_state["edit_user_pin"]
                save_data(st.session_state.data)
                st.success("Details updated successfully.")

    st.markdown('</div>', unsafe_allow_html=True)

# ── 6. Delete Account ─────────────────────────────────────────────────────────
elif page == "Delete Account":
    st.markdown('<div class="card"><div class="section-header">🗑️ Delete Account</div>', unsafe_allow_html=True)

    st.warning("This action is permanent and cannot be undone.")

    accno = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password", max_chars=4)
    confirm = st.checkbox("I understand this will permanently delete my account and all data.")

    if st.button("Delete Account"):
        if not accno or not pin:
            st.error("Please fill in all fields.")
        elif not confirm:
            st.error("Please check the confirmation box.")
        else:
            user = find_user(st.session_state.data, accno, int(pin))
            if not user:
                st.error("Invalid account number or PIN.")
            else:
                st.session_state.data.remove(user)
                save_data(st.session_state.data)
                st.success("Account deleted successfully.")

    st.markdown('</div>', unsafe_allow_html=True)