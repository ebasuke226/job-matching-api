import hashlib

class ABTestManager:
    def __init__(self):
        self.buckets = ['A', 'B']

    def assign_bucket(self, user_key: str) -> str:
        """
        ユーザーキーに基づきAB bucket割り当て
        """
        hash_value = int(hashlib.md5(user_key.encode()).hexdigest(), 16)
        bucket_index = hash_value % len(self.buckets)
        return self.buckets[bucket_index]

    def get_config(self, bucket: str) -> dict:
        """
        bucketごとの設定取得
        """
        configs = {
            'A': {'rag_enabled': True, 'top_k': 3},
            'B': {'rag_enabled': False, 'top_k': 5}
        }
        return configs.get(bucket, configs['A'])