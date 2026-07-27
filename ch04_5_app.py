#커뮤니티 클라우드라는 서비스를 통해 스트림릿 코드를 무료로 배포할 수 있는 환경 제공 
#사이트 : https://streamlit.io/cloud
# 1)github(https://github.com) 에 소스 업로드 
    # - 리파지토리(명: streamlit_deploy_test) 생성 
    # - ch04_5_app.py 업로드 

import streamlit as st
if "counter1" not in st.session_state : 
    st.session_state.counter1 =1
if "counter2" not in st.session_state : 
    st.session_state.counter2 =2    
if "counter3" not in st.session_state : 
    st.session_state.counter3 =3        

button1 = st.button("카운터1 : 1부터 1씩 증가")
button2 = st.button("카운터2 : 2부터 1씩 증가")
button3 = st.button("카운터3 : 3부터 1씩 증가")

if button1 : 
    st.session_state.counter1 = st.session_state.counter1 +1 
st.write(st.session_state.counter1)

if button2 : 
    st.session_state.counter2 = st.session_state.counter2 +1 
st.write(st.session_state.counter2)

if button3 : 
    st.session_state.counter3 = st.session_state.counter3 +1 
st.write(st.session_state.counter3)