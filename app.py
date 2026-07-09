import streamlit as st


# Task 1: The UI Shell

st.title("Echo Chamber 9000")
st.write("Welcome to the transmission portal. Please enter your identifier and the message you wish to beam into the void.")


# Task 2: Multi-Data Collection

user_name = st.text_input("Name", placeholder="Enter your designation...")
user_message = st.text_input("Message", placeholder="Type your transmission...")


# Task 3: The Action Gate

if st.button("Transmit"):
    

    # Task 4: Conditional Routing (Edge Cases)
 
    if not user_name.strip():
        st.error("Please provide your name.")
        
    elif not user_message.strip():
        st.warning("Please type a message to transmit.")
        

    # Task 5 & Advanced Challenge: Formatted Output
   
    else:
        # Core Requirement Output
        st.success(f"Transmission successful! Greetings, {user_name}. We received your message: {user_message}")
        
        # Advanced Challenge: Token Cost Estimator
        # Calculate total characters and apply the 4-character-per-token heuristic
        char_count = len(user_message)
        token_count = char_count / 4
        
        # Display the system metric using st.info()
        st.info(f"System Check: Your message will consume approximately {token_count} tokens from our context window.")