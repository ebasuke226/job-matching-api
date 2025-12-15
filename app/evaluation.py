from sqlalchemy.orm import Session
from app.db.models import UserAction, Conversation
from collections import defaultdict

class OnlineEvaluator:
    def calculate_metrics(self, db: Session, session_ids: list = None) -> dict:
        """
        オンライン評価指標計算
        """
        query = db.query(UserAction)
        if session_ids:
            query = query.filter(UserAction.session_id.in_(session_ids))

        actions = query.all()

        total_impressions = len(set((a.session_id, a.job_id) for a in actions))
        likes = len([a for a in actions if a.action_type == 'like'])
        skips = len([a for a in actions if a.action_type == 'skip'])
        clicks = len([a for a in actions if a.action_type == 'click'])
        apply_clicks = len([a for a in actions if a.action_type == 'apply_click'])

        like_rate = likes / total_impressions if total_impressions > 0 else 0.0
        skip_rate = skips / total_impressions if total_impressions > 0 else 0.0
        click_rate = clicks / total_impressions if total_impressions > 0 else 0.0
        apply_click_rate = apply_clicks / total_impressions if total_impressions > 0 else 0.0

        # レイテンシ（Conversationから）
        conversations = db.query(Conversation).all()
        latencies = [c.created_at.timestamp() for c in conversations]  # 簡易
        avg_latency = sum(latencies) / len(latencies) if latencies else 0.0

        return {
            'like_rate': like_rate,
            'skip_rate': skip_rate,
            'click_rate': click_rate,
            'apply_click_rate': apply_click_rate,
            'avg_latency': avg_latency
        }