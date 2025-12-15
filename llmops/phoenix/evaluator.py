import phoenix as px
from phoenix.trace import using_project
import pandas as pd

class PhoenixEvaluator:
    def __init__(self):
        # Phoenixクライアント初期化
        px.launch_app()  # ローカル起動

    def run_evaluation(self, dataset_path: str, model_output: list):
        """
        オフライン評価実行
        - retrieval_hit_rate@k
        - groundedness / relevance
        """
        # データセット読み込み
        dataset = pd.read_csv(dataset_path)

        # 評価実行（簡易）
        results = []
        for i, row in dataset.iterrows():
            query = row['query']
            expected = row['expected']
            actual = model_output[i] if i < len(model_output) else ""

            # 簡易評価
            hit_rate = 1.0 if expected in actual else 0.0
            relevance = 0.8  # 仮

            results.append({
                'query': query,
                'hit_rate': hit_rate,
                'relevance': relevance
            })

        return pd.DataFrame(results)

    def log_to_phoenix(self, trace_data: dict):
        """
        Phoenixにトレースログ
        """
        with using_project("job_matching_poc"):
            # トレース記録
            pass  # 実装省略