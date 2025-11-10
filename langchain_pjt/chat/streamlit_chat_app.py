import os
import openai
import streamlit as st

from openai import OpenAI
from dotenv import load_dotenv


def askChat(query) : 
    # chat-model LLM 이용해서 입력값을 전달하고 응답 반환
    response = f'{query}질문의 응답 내용입니다.'
    return response

def main() : 
    st.set_page_config(page_title="챗 모델을 이용한 응답", page_icon='💬')
    with st.sidebar :
        key = st.text_input(lable='input key', 
                            placeholder='api key',
                            value='',
                            type='password')

    st.header('요약 응답')
    txt = st.text_area('글 입력')
    if st.button('요약해줘') :
        st.info(askChat(txt))

if __name__ == "__main__" :
    main()