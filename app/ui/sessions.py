import streamlit as st
import requests

st.title("セッション / トレース一覧")

# セッション一覧取得（仮: APIがないので仮データ）
sessions = [
    {"session_id": "sess-1", "started_at": "2023-12-01", "user_key": "user-1"},
    {"session_id": "sess-2", "started_at": "2023-12-02", "user_key": "user-2"}
]

for sess in sessions:
    with st.expander(f"Session: {sess['session_id']}"):
        st.write(f"Started: {sess['started_at']}")
        st.write(f"User: {sess['user_key']}")

        # トレース一覧（仮）
        traces = [
            {"trace_id": "trace-1", "turn": 1, "input": "希望条件", "output": "推薦結果"},
            {"trace_id": "trace-2", "turn": 2, "input": "追加回答", "output": "追加推薦"}
        ]

        for trace in traces:
            st.write(f"Trace {trace['trace_id']}: {trace['input']} -> {trace['output']}")