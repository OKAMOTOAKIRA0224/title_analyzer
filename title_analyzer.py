import streamlit as st
import requests
from bs4 import BeautifulSoup
def get_google_suggest(keyword):
    url = f"https://suggestqueries.google.com/complete/search?client=firefox&q={keyword}"
    res = requests.get(url)
    suggestions = res.json()[1]
    return suggestions
def get_google_titles(keyword):

    url = f"https://duckduckgo.com/html/?q={keyword}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    res = requests.get(url, headers=headers)

    soup = BeautifulSoup(res.text, "html.parser")

    titles = []

    for a in soup.select(".result__a"):
        titles.append(a.get_text())

    return titles
st.title("ブログタイトル分析ツール")
keyword = st.text_input("タイトル生成キーワード")

templates = [
    "{}で後悔しないための3つの方法",
    "{}で損しないために今すぐやること",
    "{}の不安をなくす5つの対策",
    "{}で失敗する人の共通点",
    "{}で知らないと危険なこと",
    "{}を成功させるためのコツ",
    "{}の真実",
    "{}は本当に必要？",
    "{}で損する人の特徴",
    "{}の落とし穴",
    "{}で後悔する前に知るべきこと",
]

if keyword:
    
    suggestions = get_google_suggest(keyword)

    st.write("Google検索候補")
    for s in suggestions:
        st.write("・", s)
    st.write("生成タイトル")

    for template in templates:
        new_title = template.format(keyword)
        st.code(new_title)
    
    st.write("Google上位記事タイトル")

    titles = get_google_titles(keyword)

    for t in titles[:10]:
        st.write("・", t)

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
    keywords = ["老後", "年金", "貯金", "お金", "60代"]
    keyword_count = sum(word in title for word in keywords)
    score += keyword_count * 15

    if score >= 80:
            st.success("★★★★★ 非常に強いタイトル")
    elif score >= 60:
            st.success("★★★★☆ 良いタイトル")
    elif score >= 40:
            st.warning("★★★☆☆ もう一歩")
    else:
            st.error("★☆☆☆☆ 改善が必要")

  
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
    
    click_score = 0

    power_words = ["知らない", "危険", "損", "後悔", "真実", "失敗"]

    if any(word in title for word in power_words):
        click_score += 30

    if "?" in title or "？" in title:
        click_score += 20

    if number:
        click_score += 30

    if 20 <= length <= 30:
        click_score += 20

    st.write("クリック率予測:", click_score)

    if click_score >= 80:
        st.success("クリック率：高い")
    elif click_score >= 50:
        st.warning("クリック率：普通")
    else:
        st.error("クリック率：低い")




