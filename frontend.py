import streamlit as st
import requests

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user_data' not in st.session_state:
    st.session_state.user_data = None
if 'cookies' not in st.session_state:
    st.session_state.cookies = None

def login_user(username, password):
    """Login function"""
    url = 'http://localhost:8000/login'
    
    form_data = {
        'username': username,
        'password': password
    }
    
    try:
        response = requests.post(url, data=form_data, timeout=10)
        
        if response.status_code == 200:
            return {
                'success': True,
                'cookies': response.cookies,
                'data': response.json() if response.content else {}
            }
        else:
            return {
                'success': False,
                'message': f'Login failed: {response.status_code}'
            }
    except requests.RequestException as e:
        return {
            'success': False,
            'message': f'Error: {str(e)}'
        }

def logout():
    """Logout function"""
    st.session_state.logged_in = False
    st.session_state.user_data = None
    st.session_state.cookies = None
    st.rerun()

# Main app
def main():
    st.title("🔐 Login System")
    
    # Check if user is logged in
    if st.session_state.logged_in:
        # Show logged-in content
        st.success(f"✅ Welcome back, {st.session_state.user_data.get('username', 'User')}!")
        
        st.write("### Dashboard")
        st.write("You are now logged in!")
        
        # Display user info
        if st.session_state.user_data:
            st.write("**User Information:**")
            st.json(st.session_state.user_data)
        
        # Logout button
        if st.button("🚪 Logout", type="primary"):
            logout()
    
    else:
        # Show login form
        st.write("### Please login to continue")
        
        with st.form("login_form"):
            username = st.text_input("📧 Email/Username", placeholder="anubhav@gmail.com")
            password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
            
            col1, col2 = st.columns([1, 3])
            with col1:
                submit = st.form_submit_button("Login", type="primary", use_container_width=True)
            
            if submit:
                if not username or not password:
                    st.error("⚠️ Please enter both username and password")
                else:
                    with st.spinner("Logging in..."):
                        result = login_user(username, password)
                    
                    if result['success']:
                        # Store login state
                        st.session_state.logged_in = True
                        st.session_state.cookies = result['cookies']
                        st.session_state.user_data = result.get('data', {'username': username})
                        
                        st.success("✅ Login successful!")
                        st.rerun()
                    else:
                        st.error(f"❌ {result['message']}")

if __name__ == "__main__":
    main()