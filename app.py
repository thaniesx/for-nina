import streamlit as st

# Set up the page
st.set_page_config(page_title="I'm Sorry Sayang! 🥺", page_icon="❤️")

# Welcome Section
st.title("A Special Questionnaire For My Baby Nina ❤️ - From Thanies")
st.write("I know things are a bit tense, and you're merajuk right now. But I made this little app just for you because I wanted to see you smile.")


# Show the sticker (if you have it in the folder)
try:
    st.image("sticker.jpg", caption="Please don't be mad at this cute face! Stay cute!")
except:
    pass

st.divider()

# Question 1
st.subheader("1. How mad are you sayang? 🕵️‍♀️")
merajuk_level = st.slider("On a scale of 1-10, how mad are you right now?", 1, 10, 5)

if merajuk_level > 8:
    st.error("Woah, okay, critical danger levels! 🚨 I am so sorry!")
elif merajuk_level > 4:
    st.warning("Medium spicy! I will do better, I promise. 🥺")
else:
    st.success("Phew, there is still hope for me! 🥰")

st.write("---")

# Question 2
st.subheader("2. Do you miss us baby? 🥺")
# index=None makes sure no answer is selected until she clicks one
miss_us = st.radio("", ("Yes! I miss you muahh", "No I'm not!"), index=None)

if miss_us == "Yes! I miss you muahh":
    st.success("I miss you too sayang! ❤️")
elif miss_us == "No I'm not!":
    st.error("Tipu! I know you miss me. 😝")

st.write("---")

# Question 3
st.subheader("3. Do you want kiss sayang? 😘")
kiss = st.radio("", ("No I don't want!", "Yes I want it so bad! hehe"), index=None)

if kiss == "Yes I want it so bad! hehe":
    st.success("Muahhh! 💋 Catch it!")
elif kiss == "No I don't want!":
    st.error("Too bad, I'm giving you one anyway! 😘")

st.write("---")

# Question 4 (The Verdict)
st.subheader("4. Do you love me sayang? 😘")
st.write("So... do you forgive me?")

# Make sure session state exists
if 'forgiven' not in st.session_state:
    st.session_state.forgiven = False

col1, col2 = st.columns(2)

with col1:
    if st.button("Yes, I forgive you! 💖"):
        st.balloons() # This makes the balloons fall from the top!
        st.success("❤️YAY! Sayanggg awak!. I love you!❤️")
        st.session_state.forgiven = True

with col2:
    if st.button("No, still mad. 😤"):
        st.error("Error 404: Answer not accepted by the server. Try the other button and give your bf a kiss! 😂")
        st.session_state.forgiven = False

# THE REWARD: WHERE YOUR COUPLE PHOTOS GO!

# THE REWARD
if st.session_state.forgiven:
    st.divider()
    st.subheader("Thank you for forgiving me sayang! 🎉❤️")
    st.write("To my beautiful sayang,")
    st.write("I know things have been a bit bumpy lately, and it is so much harder when I can't just come over and pull you into a big hug. Even though we are miles apart right now, my heart is always right there with you.")
    st.write("I hate it when you're merajuk with me, but it just reminds me how much you mean to me and how much I hate being disconnected from you. I promise to always try my best for us. Let's not be mad anymore, okay? I miss you so much, baby, and I can't wait until the day I can hold your hand again. I love you.")


    
    # --- PUT YOUR PHOTOS HERE ---
    try:
        # Just change these file names to match your actual photos!
        st.image("melaka.jpg", caption="Our Melaka trip! ❤️")
        st.image("desert.png", caption="Ready for our next adventure!")
    except:
        st.info("(Go back to your boyfriend because he don't want to let you go no matter what happen. He loves you more than himself!)")