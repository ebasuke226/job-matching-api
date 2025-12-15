# 求人マッチングエージェント PoC + LLMOps基盤 タスク一覧

## フェーズ1: PoC開発（優先）

- [x] Docker Composeファイル作成（インフラ定義）
- [x] RDB DDL作成（求人・ユーザー・企業テーブル）
- [x] Vector DBセットアップ（Qdrant等）
- [x] LangGraphノード設計（推薦・質問生成ノード）
- [x] crewAI統合ノード実装
- [x] APIエンドポイント実装（/v1/sessions）
- [x] APIエンドポイント実装（/v1/chat）
- [x] APIエンドポイント実装（/v1/actions）
- [x] 基本RAG実装（企業情報検索）
- [x] UIチャット画面実装（基本レイアウト）
- [x] UI求人カード実装（表示・操作ボタン）
- [x] UIセッション一覧実装
- [x] eventログ書き込み実装（基本構造）
- [x] 匿名化処理実装（PII除去）

## フェーズ2: LLMOps基盤整備（並行）

- [x] Langfuseセットアップ（インストール・設定）
- [ ] Phoenixセットアップ（インストール・設定）
- [ ] MLflowセットアップ（インストール・設定）
- [ ] Langfuse送信実装（trace/span連携）
- [ ] ログ統合スクリプト作成（eventから各ツール）
- [ ] 匿名化処理強化（ハッシュ・置換）
- [ ] 評価データセット準備（匿名化済み）

## フェーズ3: 統合・評価実行

- [x] Langfuse連携強化（LLM call記録）
- [x] Phoenix評価スクリプト作成（retrieval_hit_rate）
- [x] MLflow記録実装（実験run作成）
- [x] ABテスト準備（bucket割り当て）
- [x] オンライン評価指標実装（like_rate等）
- [x] 評価実行UI実装
- [x] 初回評価実行（Phoenix + MLflow）

## フェーズ4: 改善・拡張

- [ ] 評価結果分析
- [ ] モデル・プロンプト改善
- [ ] 基盤拡張（別案件流用準備）
- [ ] セキュリティ強化（監査対応）
