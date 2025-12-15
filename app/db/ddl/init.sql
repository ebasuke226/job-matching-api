-- 求人テーブル
CREATE TABLE jobs (
    job_id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    company_id INT,
    location VARCHAR(255),
    salary_min INT,
    salary_max INT,
    required_skills TEXT,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 企業テーブル
CREATE TABLE companies (
    company_id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    website VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ユーザー（求職者）テーブル
CREATE TABLE users (
    user_key VARCHAR(36) PRIMARY KEY, -- UUID
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- セッションテーブル
CREATE TABLE sessions (
    session_id VARCHAR(36) PRIMARY KEY,
    user_key VARCHAR(36) REFERENCES users(user_key),
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ended_at TIMESTAMP
);

-- 会話テーブル
CREATE TABLE conversations (
    conversation_id SERIAL PRIMARY KEY,
    session_id VARCHAR(36) REFERENCES sessions(session_id),
    turn_index INT NOT NULL,
    user_input TEXT,
    agent_output TEXT,
    trace_id VARCHAR(36),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 推薦テーブル
CREATE TABLE recommendations (
    recommendation_id SERIAL PRIMARY KEY,
    conversation_id INT REFERENCES conversations(conversation_id),
    job_id INT REFERENCES jobs(job_id),
    rank INT,
    score FLOAT,
    reason TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ユーザーアクションテーブル
CREATE TABLE user_actions (
    action_id SERIAL PRIMARY KEY,
    session_id VARCHAR(36) REFERENCES sessions(session_id),
    job_id INT REFERENCES jobs(job_id),
    action_type VARCHAR(50), -- like, skip, click, apply_click, bookmark
    dwell_ms INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- eventログテーブル
CREATE TABLE events (
    event_id SERIAL PRIMARY KEY,
    event_type VARCHAR(50), -- trace, span, llm_call, retrieval_hit, recommendation, user_action
    trace_id VARCHAR(36),
    span_id VARCHAR(36),
    session_id VARCHAR(36),
    user_key VARCHAR(36),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data JSONB
);