import os
import streamlit as st
from google import genai

# 1. 画面の基本設定
st.set_page_config(
    page_title="Study Helper App",
    page_icon="📘",
    layout="centered",
)

st.title("📘 勉強サポートミニアプリ")
st.caption("ノートや教科書の文章を貼り付けて、使い方を試してみよう！")

# 2. APIキーの取得（環境変数 GEMINI_API_KEY がなければ画面から入力）
api_key = os.getenv("GEMINI_API_KEY") or st.text_input(
    "Gemini API Key を入力してください",
    type="password",
)

# 3. 入力欄（テキストとモード選択）
source_text = st.text_area(
    "ここにまとめたい文章やメモを貼り付けてください",
    height=180,
    placeholder="例：光合成は植物が光のエネルギーを使って、水と二酸化炭素から栄養分を作る働きです……",
)

mode = st.selectbox(
    "やってほしいことを選んでください",
    [
        "3行でわかりやすくまとめる",
        "中学生向けにやさしく説明する",
        "確認クイズを3問作る",
    ],
)

# 4. ボタンが押されたときの処理
if st.button("実行する", type="primary"):
    if not api_key:
        st.warning("先に Gemini API Key を入力してください。")
    elif not source_text.strip():
        st.warning("文章を入力してください。")
    else:
        prompt = f"""
あなたは学習をサポートするアシスタントです。
以下の文章をもとに、「{mode}」を実行して日本語で出力してください。

【元の文章】
{source_text}
"""
        with st.spinner("考え中..."):
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt,
                )
                st.divider()
                st.subheader("結果")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"エラーが出ました: {e}")
