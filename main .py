import streamlit as st

st.title("🎬 AI Video Generator")
user_msg = st.text_input("ဘာပြောခိုင်းချင်လဲ:")

if st.button("Generate Video"):
    if user_msg:
        st.write(f"'{user_msg}' အတွက် ဗီဒီယို ဖန်တီးနေပါပြီ...")
    else:
        st.warning("စာသား အရင်ရိုက်ပါ။")
