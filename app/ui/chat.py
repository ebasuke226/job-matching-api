import streamlit as st
import requests

st.title("求人マッチングエージェント PoC")

# セッション管理
if "session_id" not in st.session_state:
    # 新規セッション作成
    response = requests.post("http://localhost:8000/v1/sessions")
    if response.status_code == 200:
        data = response.json()
        st.session_state.session_id = data["session_id"]
        st.session_state.user_key = data["user_key"]
    else:
        st.error("セッション作成失敗")

# チャット履歴
if "messages" not in st.session_state:
    st.session_state.messages = []

# チャット表示
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ユーザー入力
if prompt := st.chat_input("希望条件を入力してください"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # API呼び出し
    response = requests.post("http://localhost:8000/v1/chat", json={
        "session_id": st.session_state.session_id,
        "message": prompt,
        "rag_enabled": True
    })

    if response.status_code == 200:
        data = response.json()
        # 推薦表示
        with st.chat_message("assistant"):
            st.markdown("おすすめ求人:")
            for rec in data["recommendations"]:
                st.write(f"- {rec['job_id']}: {rec['reason']}")
            if data["additional_questions"]:
                st.markdown("追加質問:")
                for q in data["additional_questions"]:
                    st.write(f"- {q}")
    else:
        st.error("チャット失敗")