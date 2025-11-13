import streamlit as st

st.title("session_state なし（文字を保持）")

# -----------------------------
# セッションステートの初期化
# -----------------------------
#if "name" not in st.session_state:
#    st.session_state.name = ""



#if "survey" not in st.session_state:
#    st.session_state.survey = None  # 「良い / 悪い」の回答

survey = None

# -----------------------------
# 入力欄（テキストを session_state に保存）
# -----------------------------
name = st.text_input("名前を入力してください:")

# -----------------------------
# 名前の確定ボタン
# -----------------------------
if st.button("名前を確定"):
    st.write("あなたの名前:", name)


st.markdown("---")

# -----------------------------
# アンケートボタン 2つ
# -----------------------------
st.write("### 🔽 アンケートに回答してください ↓")

col1, col2 = st.columns(2)
with col1:
    if st.button("👍 良い"):
        #st.session_state.survey = "良い"
        survey = "良い"

with col2:
    if st.button("👎 微妙"):
        #st.session_state.survey = "微妙"
        survey = "微妙"

# 結果表示
#if st.session_state.survey is not None:
#st.success(f"アンケートの回答：{st.session_state.survey}")

#st.write(f"{st.session_state.name}さんが{st.session_state.survey}と答えました。")
st.write(f"{name}さんが{survey}と答えました。")
