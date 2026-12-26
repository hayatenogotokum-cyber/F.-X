import os
import streamlit as st
from PIL import Image
from google import genai

# 1. 画面設定
st.set_page_config(
    page_title="FX Candle Reader Demo",
    page_icon="🕯️",
    layout="centered",
)

st.title("🕯️ FXローソク足 読み方メモ（学習用）")
st.caption("FXチャートのスクショをアップして、ローソク足の特徴や反発ポイントを整理します（※学習用・売買助言ではありません）。")

# 2. APIキーの取得
api_key = os.getenv("GEMINI_API_KEY") or st.text_input(
    "Gemini API Key を入力してください",
    type="password",
)

# 3. チャート画像アップローダーと観察ポイントの選択
uploaded_file = st.file_uploader(
    "FXチャートの画像をアップロード（PNG / JPG）",
    type=["png", "jpg", "jpeg"],
)

focus = st.selectbox(
    "特に見てみたい観点",
    [
        "全体（トレンド・ローソク足・反発ライン）",
        "直近のローソク足（陽線/陰線・ヒゲ・勢い）",
        "サポート/レジスタンスと反発しそうな位置",
    ],
)

# 4. ボタンを押したときの処理
if st.button("チャートを確認する", type="primary"):
    if not api_key:
        st.warning("先に Gemini API Key を入力してください。")
    elif uploaded_file is None:
        st.warning("チャート画像をアップロードしてください。")
    else:
        image = Image.open(uploaded_file)

        prompt = f"""
あなたはFXのテクニカル分析の学習をサポートするアシスタントです。
提供されたFXのローソク足チャート画像を見て、画像から読み取れる視覚情報をもとに
「{focus}」を中心に、以下の項目を日本語でわかりやすく整理してください。
※投資助言やエントリー・損切り・利確の推奨ではなく、チャートの読み方の整理として書いてください。

1. 全体の流れ（高値・安値の切り上がり／切り下がり、レンジかトレンドか）
2. ローソク足の特徴（直近の足の色・実体の大きさ・上下のヒゲ、勢いの強弱）
3. サポート／レジスタンスと反発のポイント
   - 意識されそうな水準やラインの位置
   - 反発（バウンス）や押し戻しのサインが見られるか
4. 学習用のチェックポイント（どこに注目して値動きを追うべきか）
"""

        with st.spinner("ローソク足を確認中..."):
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=[image, prompt],
                )
                st.image(image, caption="読み込んだチャート画像", use_container_width=True)
                st.divider()
                st.subheader("整理メモ")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"エラーが出ました: {e}")
