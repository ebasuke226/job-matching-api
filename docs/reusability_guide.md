# LLMOps基盤 別案件流用ガイド

## 概要
本基盤は求人マッチングPoCで構築したLLMOpsツール群を、別案件で再利用するためのガイド。

## 再利用可能なコンポーネント

### 1. LLMラッパー (app/llm/wrapper.py)
- 機能: OpenAI API呼び出し + 匿名化 + Langfuse記録
- 流用方法: モデル名・プロンプトを変更して使用
- 依存: openai, langfuse

### 2. 匿名化処理 (app/llm/anonymizer.py)
- 機能: PII検出・置換・ハッシュ化
- 流用方法: パターン追加で拡張
- 注意: 各案件のPII要件に合わせ調整

### 3. Langfuse統合 (llmops/langfuse/)
- 機能: trace/span/LLM call記録
- 流用方法: sender.py をインポート
- 設定: APIキー変更

### 4. Phoenix評価 (llmops/phoenix/)
- 機能: オフライン評価実行
- 流用方法: evaluator.py をカスタマイズ
- メトリクス: 案件に応じて追加

### 5. MLflow実験管理 (llmops/mlflow/)
- 機能: パラメータ・メトリクス・成果物記録
- 流用方法: tracker.py を使用
- 拡張: カスタムメトリクス追加

### 6. ログ統合 (llmops/integrator.py)
- 機能: eventログから各ツール連携
- 流用方法: イベントタイプ追加で拡張

## セットアップ手順

1. リポジトリクローン
2. requirements.txt インストール
3. 各ツール設定 (APIキー等)
4. DBスキーマ適用
5. テスト実行

## カスタマイズポイント

- プロンプト: prompts/ ディレクトリ
- UI: app/ui/ テンプレート使用
- API: app/api/ エンドポイント拡張
- 評価: scripts/ スクリプト修正

## 注意事項

- PII処理は各案件の法務確認必須
- 外部送信は同意取得を検討
- セキュリティ監査を定期実施