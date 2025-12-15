from langgraph import State
from typing import Dict, List, Any

class AgentState(State):
    user_input: str
    session_id: str
    trace_id: str
    rag_enabled: bool
    recommendations: List[Dict[str, Any]] = []
    additional_questions: List[str] = []

def recommend_node(state: AgentState) -> AgentState:
    """
    求人推薦ノード
    - RDBから候補抽出
    - RAG有効時、Vector DBで企業情報補強
    - crewAIでランキング・理由生成
    """
    # TODO: 実装
    # 1. RDBクエリで求人候補取得
    # 2. RAG有効時、Vector DB検索
    # 3. crewAIでランキング
    # 4. 推薦リスト生成

    state.recommendations = [
        {"job_id": 1, "rank": 1, "reason": "スキルマッチが高い"},
        {"job_id": 2, "rank": 2, "reason": "経験年数が適している"}
    ]
    return state