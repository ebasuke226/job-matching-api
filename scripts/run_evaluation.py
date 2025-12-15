#!/usr/bin/env python3
"""
初回評価実行スクリプト
Phoenix + MLflow
"""

from llmops.phoenix.evaluator import PhoenixEvaluator
from llmops.mlflow.tracker import MLflowTracker

def main():
    # 評価データセット
    dataset_path = "data/eval_dataset.csv"

    # モデル出力（仮: 実際はPoC実行結果を使用）
    model_outputs = [
        "ソフトウェアエンジニアの求人をおすすめします。スキルマッチ度が高いです。",
        "東京エリアの営業職求人をご紹介します。",
        "年収500万円以上のポジションを検索しました。"
    ]

    # Phoenix評価実行
    phoenix = PhoenixEvaluator()
    eval_result = phoenix.run_evaluation(dataset_path, model_outputs)

    print("評価結果:")
    print(eval_result['results'])
    print("メトリクス:", eval_result['metrics'])

    # MLflow記録
    mlflow_tracker = MLflowTracker()
    mlflow_tracker.log_evaluation_results(eval_result['metrics'])

    print("MLflowに記録完了")

if __name__ == "__main__":
    main()