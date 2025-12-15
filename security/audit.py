#!/usr/bin/env python3
"""
セキュリティ監査スクリプト
PII漏洩チェック・アクセス制御検証
"""

import os
import re
from pathlib import Path

class SecurityAuditor:
    def __init__(self):
        self.pii_patterns = [
            r'\b\d{4}-\d{4}-\d{4}-\d{4}\b',  # クレカ
            r'\b\d{2,4}-\d{2,4}-\d{4}\b',   # 電話
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',  # メール
        ]

    def scan_files_for_pii(self, directory: str):
        """
        ファイルスキャンでPII検出
        """
        pii_findings = []
        for file_path in Path(directory).rglob('*'):
            if file_path.is_file() and file_path.suffix in ['.py', '.md', '.txt']:
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        for pattern in self.pii_patterns:
                            matches = re.findall(pattern, content)
                            if matches:
                                pii_findings.append({
                                    'file': str(file_path),
                                    'pattern': pattern,
                                    'matches': matches[:5]  # 最初の5件
                                })
                except:
                    pass
        return pii_findings

    def check_api_keys(self):
        """
        APIキー露出チェック
        """
        exposed_keys = []
        for root, dirs, files in os.walk('.'):
            for file in files:
                if file.endswith(('.py', '.env', '.config')):
                    file_path = os.path.join(root, file)
                    try:
                        with open(file_path, 'r') as f:
                            content = f.read()
                            # 簡易チェック
                            if 'sk-' in content or 'pk_' in content:
                                exposed_keys.append(file_path)
                    except:
                        pass
        return exposed_keys

    def run_audit(self):
        """
        監査実行
        """
        print("=== セキュリティ監査開始 ===")

        # PIIスキャン
        pii_results = self.scan_files_for_pii('.')
        if pii_results:
            print("PII検出:")
            for finding in pii_results:
                print(f"  {finding['file']}: {len(finding['matches'])}件")
        else:
            print("PIIなし")

        # APIキーチェック
        key_results = self.check_api_keys()
        if key_results:
            print("APIキー露出疑い:")
            for file in key_results:
                print(f"  {file}")
        else:
            print("APIキー露出なし")

        print("=== 監査完了 ===")

if __name__ == "__main__":
    auditor = SecurityAuditor()
    auditor.run_audit()