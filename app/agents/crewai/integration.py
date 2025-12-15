from crewai import Agent, Task, Crew
from textwrap import dedent

class CrewAIIntegration:
    def __init__(self):
        self.ranking_agent = Agent(
            role="求人ランキングエージェント",
            goal="ユーザー希望に基づき求人をランキング",
            backstory=dedent("""
                あなたは求人マッチングの専門家です。
                ユーザーのスキル・希望・経験を分析し、
                最適な求人をランキングします。
            """)
        )

        self.question_agent = Agent(
            role="質問生成エージェント",
            goal="追加情報を得るための質問を生成",
            backstory=dedent("""
                あなたはキャリアカウンセラーです。
                ユーザーの回答から不足情報を特定し、
                適切な質問を生成します。
            """)
        )

    def rank_jobs(self, user_input: str, job_candidates: list) -> list:
        """
        求人ランキングタスク実行
        """
        task = Task(
            description=f"以下のユーザー希望に基づき、求人候補をランキングせよ: {user_input}",
            agent=self.ranking_agent,
            expected_output="ランキングされた求人リスト（job_id, rank, reason）"
        )

        crew = Crew(agents=[self.ranking_agent], tasks=[task])
        result = crew.kickoff()
        # TODO: 結果パース
        return job_candidates  # 仮

    def generate_questions(self, user_input: str, conversation_history: list) -> list:
        """
        質問生成タスク実行
        """
        task = Task(
            description=f"会話履歴から追加質問を生成: {conversation_history}",
            agent=self.question_agent,
            expected_output="追加質問リスト"
        )

        crew = Crew(agents=[self.question_agent], tasks=[task])
        result = crew.kickoff()
        # TODO: 結果パース
        return ["希望勤務地は？", "年収希望は？"]  # 仮