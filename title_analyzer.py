import streamlit as st
st.title("ブログタイトル分析ツール")
title=st.text_input("タイトルを入力してください")
if title:
    length=len(title)
    score=0
    if length<15:
        score+=10
    elif 15<=length<=30:
        score+=40
    else:
        score+=20

    number=any(char.isdigit() for char in title)
    if number:
        score+=30
    st.write("スコア:", score)
    st.write("文字数:", length)
    if number:
        st.success("数字が含まれています")
    else:
        st.warning("数字を入れたら強くなります")    

    if length<15:
        st.warning("短いです")
    elif 15<=length<=30:
        st.success("理想の文字数です")
    else:
        st.warning("長いです")

