import mlflow
import mlflow.sklearn

class MLflowTracker:
    def __init__(self, experiment_name: str = "job_matching_poc"):
        mlflow.set_experiment(experiment_name)

    def start_run(self, run_name: str):
        """
        実験run開始
        """
        mlflow.start_run(run_name=run_name)

    def log_params(self, params: dict):
        """
        パラメータ記録
        """
        for key, value in params.items():
            mlflow.log_param(key, value)

    def log_metrics(self, metrics: dict):
        """
        メトリクス記録
        """
        for key, value in metrics.items():
            mlflow.log_metric(key, value)

    def log_artifact(self, file_path: str):
        """
        アーティファクト記録
        """
        mlflow.log_artifact(file_path)

    def end_run(self):
        """
        run終了
        """
        mlflow.end_run()

    def log_evaluation_results(self, results: dict):
        """
        評価結果記録
        """
        with mlflow.start_run(run_name="evaluation_run"):
            self.log_params({"evaluation_type": "offline"})
            self.log_metrics(results)