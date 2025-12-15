import re
import hashlib

class Anonymizer:
    def __init__(self):
        # PIIパターン
        self.pii_patterns = {
            'name': r'\b[A-Z][a-z]+\s[A-Z][a-z]+\b',  # 簡易氏名
            'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            'phone': r'\b\d{2,4}-\d{2,4}-\d{4}\b',
            'address': r'\b\d+-\d+-\d+\b'  # 簡易住所
        }

    def anonymize_text(self, text: str) -> str:
        """
        テキスト匿名化
        - PII除去または置換
        - 要約化
        """
        # PII置換
        for key, pattern in self.pii_patterns.items():
            matches = re.findall(pattern, text)
            for match in matches:
                hashed = self.hash_pii(match)
                text = text.replace(match, f"[{key}_{hashed[:8]}]")  # ハッシュ置換

        # 要約（長文の場合）
        if len(text) > 500:
            text = text[:200] + "...[truncated]"

        return text

    def hash_pii(self, value: str) -> str:
        """
        PIIハッシュ化
        """
        return hashlib.sha256(value.encode()).hexdigest()

    def anonymize_log_data(self, data: dict) -> dict:
        """
        ログデータ匿名化
        """
        if 'input' in data:
            data['input_digest'] = self.anonymize_text(data['input'])
        if 'output' in data:
            data['output_digest'] = self.anonymize_text(data['output'])
        return data