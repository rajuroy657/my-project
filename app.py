import streamlit as st

# ---------------- STYLE ---------------- #
st.set_page_config(page_title="Bank App", page_icon="🏦", layout="wide")

st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    .title {
        font-size: 28px;
        font-weight: bold;
        color: #2c3e50;
    }
    .balance {
        font-size: 26px;
        color: green;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------- BANK CLASS ---------------- #
class BankApplication:
    def __init__(self, name, account_number, age, mobile_number, balance):
        self.name = name
        self.account_number = account_number
        self.age = age
        self.mobile_number = mobile_number
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True, f"Withdrawn ₹{amount}"
        return False, "Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"Deposited ₹{amount}"

# ---------------- SESSION ---------------- #
if "account" not in st.session_state:
    st.session_state.account = None

# ---------------- SIDEBAR ---------------- #
st.sidebar.title("🏦 Bank Menu")
menu = st.sidebar.radio("Navigate", ["Create Account", "Dashboard"])

# ---------------- CREATE ACCOUNT ---------------- #
if menu == "Create Account":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="title">📝 Create Account</div>', unsafe_allow_html=True)

    name = st.text_input("Name")
    acc_no = st.text_input("Account Number")
    age = st.number_input("Age", min_value=1)
    mobile = st.text_input("Mobile Number")
    balance = st.number_input("Initial Balance", min_value=0)

    if st.button("Create"):
        if name and acc_no:
            st.session_state.account = BankApplication(name, acc_no, age, mobile, balance)
            st.success("🎉 Account Created!")
        else:
            st.error("Please fill all details")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- DASHBOARD ---------------- #
elif menu == "Dashboard":
    if st.session_state.account is None:
        st.warning("⚠️ Please create an account first")
    else:
        acc = st.session_state.account

        # Top Section
        col1, col2 = st.columns(2)

        with col1:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.write("### 👤 User Info")
            st.write(f"**Name:** {acc.name}")
            st.write(f"**Account No:** {acc.account_number}")
            st.write(f"**Mobile:** {acc.mobile_number}")
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.write("### 💰 Balance")
            st.markdown(f'<div class="balance">₹ {acc.balance}</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        # Operations
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.write("### ⚙️ Operations")

        action = st.selectbox("Choose Action", ["Deposit", "Withdraw"])

        amount = st.number_input("Enter Amount", min_value=0)

        if action == "Deposit":
            if st.button("Deposit"):
                msg = acc.deposit(amount)
                st.success(msg)

        elif action == "Withdraw":
            if st.button("Withdraw"):
                success, msg = acc.withdraw(amount)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)

        st.markdown('</div>', unsafe_allow_html=True)