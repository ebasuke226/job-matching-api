#!/usr/bin/env python3
"""
評価結果分析スクリプト
"""

import pandas as pd
import matplotlib.pyplot as plt

def analyze_results(eval_results_path: str):
    """
    評価結果分析
    """
    df = pd.read_csv(eval_results_path)

    # 基本統計
    print("基本統計:")
    print(df.describe())

    # ヒットレート分布
    plt.figure(figsize=(10, 6))
    plt.hist(df['hit_rate'], bins=10, alpha=0.7)
    plt.title('Retrieval Hit Rate Distribution')
    plt.xlabel('Hit Rate')
    plt.ylabel('Frequency')
    plt.savefig('analysis_hit_rate.png')
    plt.show()

    # 改善提案
    avg_hit_rate = df['hit_rate'].mean()
    if avg_hit_rate < 0.5:
        print("改善提案: 検索アルゴリズムの改善が必要")
    else:
        print("良好なパフォーマンス")

if __name__ == "__main__":
    # 仮: 実際はMLflowから取得
    analyze_results("data/eval_dataset.csv")