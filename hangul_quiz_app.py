import streamlit as st
import pandas as pd
import random

st.title("ハングル単語クイズ（4・5級）")

# --- CSV読み込み ---
uploaded_file = st.file_uploader("単語CSVをアップロード（列名: kr, jp）", type="csv")

if uploaded_file is None:
    st.info("CSVファイルをアップロードしてください")
    st.stop()

words_df = pd.read_csv(uploaded_file)

if not {"kr", "jp"}.issubset(words_df.columns):
    st.error("CSVは kr（韓国語）, jp（日本語）の列が必要です")
    st.stop()

words = words_df.to_dict("records")


# --- セッション状態初期化 ---
if "quiz_words" not in st.session_state:
    st.session_state.quiz_words = random.sample(words, len(words))

if "current" not in st.session_state:
    st.session_state.current = 0

if "wrong" not in st.session_state:
    st.session_state.wrong = []

if "review_mode" not in st.session_state:
    st.session_state.review_mode = False


# --- 出題リスト選択 ---
quiz_list = st.session_state.wrong if st.session_state.review_mode else st.session_state.quiz_words


if st.session_state.current >= len(quiz_list):
    st.success("終了！")

    if not st.session_state.review_mode and st.session_state.wrong:
        if st.button("復習モード開始"):
            st.session_state.review_mode = True
            st.session_state.current = 0
            st.rerun()

    elif st.session_state.review_mode:
        st.info("復習も終了！お疲れ様！")

    st.stop()


# --- 現在の問題 ---
word = quiz_list[st.session_state.current]

st.subheader(f"Q{st.session_state.current + 1}")
st.write(f"韓国語： **{word['kr']}**")

answer = st.text_input("日本語の意味を入力")

if st.button("答える"):
    if answer.strip() == str(word["jp"]):
        st.success("正解！")
    else:
        st.error(f"不正解！ 正解：{word['jp']}")
        if not st.session_state.review_mode:
            st.session_state.wrong.append(word)

    st.session_state.current += 1
    st.rerun()


if st.button("スキップ"):
    if not st.session_state.review_mode:
        st.session_state.wrong.append(word)
    st.session_state.current += 1
    st.rerun()


st.write(f"進捗：{st.session_state.current}/{len(quiz_list)}")
