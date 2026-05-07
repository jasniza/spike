import streamlit as st
import streamlit_authenticator as stauth
import yaml
from yaml.loader import SafeLoader
from database import Database

db = Database()

# User credentials
def load_users_from_db():
    users_df = db.get_all_users()
    credentials = {
        "usernames": {}
    }
    for _, row in users_df.iterrows():
        credentials["usernames"][row['username']] = {
            "email": row['email'],
            "name": row['name'],
            "password": row['password'],  # Already hashed
            "role": row['role'],
            "agency": row['agency']
        }
    return credentials

def init_auth():
    # Simple authentication without yaml file
    if 'authentication_status' not in st.session_state:
        st.session_state['authentication_status'] = None
    
    # Login form
    if st.session_state['authentication_status'] is None:
        with st.form("Login"):
            st.subheader("🔐 Login SPIKE-T")
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")
            
            if submitted:
                user_df = db.get_user(username)
                if len(user_df) > 0:
                    # Simple password check (in production, use hashing)
                    if password == user_df.iloc[0]['password']:
                        st.session_state['authentication_status'] = True
                        st.session_state['username'] = username
                        st.session_state['name'] = user_df.iloc[0]['name']
                        st.session_state['role'] = user_df.iloc[0]['role']
                        st.session_state['agency'] = user_df.iloc[0]['agency']
                        st.rerun()
                    else:
                        st.error("Password salah")
                else:
                    st.error("Username tidak dijumpai")
        
        st.stop()
    
    elif st.session_state['authentication_status'] is False:
        st.error("Sila login")
        st.stop()
    
    # Show logout button in sidebar
    with st.sidebar:
        st.divider()
        st.write(f"👤 **{st.session_state.get('name', 'User')}**")
        st.write(f"🏢 {st.session_state.get('agency', '')}")
        st.write(f"⭐ Role: {st.session_state.get('role', '')}")
        if st.button("🚪 Logout"):
            for key in ['authentication_status', 'username', 'name', 'role', 'agency']:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

def check_role(required_roles):
    """Check if current user has required role"""
    if st.session_state.get('role') not in required_roles:
        st.error(f"Akses ditolak. Anda memerlukan role: {', '.join(required_roles)}")
        st.stop()