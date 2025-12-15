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

        results = []
        total_hit_rate = 0.0
        total_relevance = 0.0

        for i, row in dataset.iterrows():
            query = row['query']
            expected = row['expected']
            actual = model_output[i] if i < len(model_output) else ""

            # retrieval_hit_rate@k (k=1 for simplicity)
            hit_rate = 1.0 if expected.lower() in actual.lower() else 0.0
            total_hit_rate += hit_rate

            # relevance (簡易: キーワードマッチ)
            relevance = len(set(expected.split()) & set(actual.split())) / len(set(expected.split())) if expected.split() else 0.0
            total_relevance += relevance

            results.append({
                'query': query,
                'hit_rate': hit_rate,
                'relevance': relevance
            })

        avg_hit_rate = total_hit_rate / len(dataset)
        avg_relevance = total_relevance / len(dataset)

        return {
            'results': pd.DataFrame(results),
            'metrics': {
                'retrieval_hit_rate@1': avg_hit_rate,
                'average_relevance': avg_relevance
            }
        }

    def log_to_phoenix(self, trace_data: dict):
        """
        Phoenixにトレースログ
        """
        with using_project("job_matching_poc"):
            # トレース記録
            pass  # 実装省略