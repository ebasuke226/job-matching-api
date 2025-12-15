import streamlit as st
from llmops.phoenix.evaluator import PhoenixEvaluator
from llmops.mlflow.tracker import MLflowTracker
from app.evaluation import OnlineEvaluator
import pandas as pd

st.title("評価実行・結果確認")

# データセット選択
dataset_path = st.selectbox("評価データセット", ["data/eval_dataset.csv"])

# モデル出力（仮）
model_outputs = ["ソフトウェアエンジニア求人", "営業職求人", "高年収求人"]

if st.button("評価実行"):
    # Phoenix評価
    phoenix = PhoenixEvaluator()
    eval_result = phoenix.run_evaluation(dataset_path, model_outputs)

    st.subheader("評価結果")
    st.dataframe(eval_result['results'])
    st.write("メトリクス:", eval_result['metrics'])

    # MLflow記録
    mlflow_tracker = MLflowTracker()
    mlflow_tracker.log_evaluation_results(eval_result['metrics'])

    st.success("評価完了・MLflowに記録")

# オンライン評価
st.subheader("オンライン評価指標")
# DB接続が必要だが、仮データ
online_metrics = {
    'like_rate': 0.3,
    'click_rate': 0.2,
    'avg_latency': 2.5
}
st.json(online_metrics)