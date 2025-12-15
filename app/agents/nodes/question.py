from langgraph import State
from typing import Dict, List, Any

class AgentState(State):
    user_input: str
    session_id: str
    trace_id: str
    rag_enabled: bool
    recommendations: List[Dict[str, Any]] = []
    additional_questions: List[str] = []

def question_node(state: AgentState) -> AgentState:
    """
    追加質問生成ノード
    - ユーザー入力から不足情報を特定
    - crewAIで質問生成
    """
    # TODO: 実装
    # 1. 現在の情報分析
    # 2. crewAIで質問生成

    state.additional_questions = [
        "希望する勤務地はどこですか？",
        "年収の希望はありますか？"
    ]
    return state