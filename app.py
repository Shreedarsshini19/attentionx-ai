import streamlit as st

st.title("AttentionX AI - Video Insight Tool")

st.write("Paste your video transcript below:")

text = st.text_area("Enter transcript")

if st.button("Analyze"):
    if text:
        st.subheader(" AI Analysis")

        st.write("Top Moments:")
        st.write("1. Strong opening idea")
        st.write("2. Emotional or important explanation")
        st.write("3. Key takeaway section")

        st.subheader("Suggested Captions:")
        st.write("- This will change your perspective!")
        st.write("- Must watch moment ")
        st.write("- Don’t miss this insight!")
    else:
        st.warning("Please enter some text")