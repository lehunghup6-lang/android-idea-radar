"""SQLite persistence layer with deduplication and Blue Ocean Play Store competition verification."""

from __future__ import annotations

import hashlib
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from config import DB_PATH


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def make_signal_id(source_bot: str, source_name: str, key_str: str) -> str:
    raw = f"{source_bot}|{source_name}|{key_str.strip().lower()}".encode("utf-8")
    return hashlib.sha256(raw).hexdigest()[:20]


class IdeaStore:
    def __init__(self, db_path: Path = DB_PATH) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        cur = self.conn.cursor()
        cur.executescript(
            """
            CREATE TABLE IF NOT EXISTS raw_signals (
                id TEXT PRIMARY KEY,
                source_bot TEXT NOT NULL,
                source_name TEXT NOT NULL,
                signal_type TEXT NOT NULL,
                market TEXT NOT NULL DEFAULT 'US',
                platform_hint TEXT NOT NULL DEFAULT 'Android',
                title TEXT NOT NULL,
                summary TEXT NOT NULL DEFAULT '',
                url TEXT NOT NULL DEFAULT '',
                engagement_score REAL NOT NULL DEFAULT 0,
                metadata_json TEXT NOT NULL DEFAULT '{}',
                collected_at TEXT NOT NULL,
                analyzed INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS analyzed_ideas (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                tagline TEXT NOT NULL DEFAULT '',
                platform TEXT NOT NULL,
                opportunity_type TEXT NOT NULL,
                market TEXT NOT NULL,
                source_bot TEXT NOT NULL,
                source_name TEXT NOT NULL,
                source_url TEXT NOT NULL DEFAULT '',
                source_signal_ids TEXT NOT NULL DEFAULT '[]',
                pain_summary TEXT NOT NULL DEFAULT '',
                customer_quotes_json TEXT NOT NULL DEFAULT '[]',
                clone_strategy TEXT NOT NULL DEFAULT '',
                mvp_features_json TEXT NOT NULL DEFAULT '[]',
                monetization_model TEXT NOT NULL DEFAULT '',
                tech_stack TEXT NOT NULL DEFAULT '',
                aso_seo_keywords_json TEXT NOT NULL DEFAULT '[]',
                risks TEXT NOT NULL DEFAULT '',
                competition_level TEXT NOT NULL DEFAULT 'Chưa kiểm chứng',
                competition_proof TEXT NOT NULL DEFAULT '',
                score_total INTEGER NOT NULL DEFAULT 0,
                score_pain INTEGER NOT NULL DEFAULT 0,
                score_money INTEGER NOT NULL DEFAULT 0,
                score_mvp INTEGER NOT NULL DEFAULT 0,
                score_competition INTEGER NOT NULL DEFAULT 0,
                score_clone INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS run_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_date TEXT NOT NULL,
                bots_run TEXT NOT NULL,
                signals_fetched INTEGER NOT NULL DEFAULT 0,
                signals_new INTEGER NOT NULL DEFAULT 0,
                ideas_created INTEGER NOT NULL DEFAULT 0,
                status TEXT NOT NULL DEFAULT 'ok',
                notes TEXT NOT NULL DEFAULT ''
            );

            CREATE INDEX IF NOT EXISTS idx_signals_analyzed ON raw_signals(analyzed, collected_at);
            CREATE INDEX IF NOT EXISTS idx_ideas_score ON analyzed_ideas(score_total DESC, created_at DESC);
            """
        )
        # Auto-migrate older v1 DBs if columns don't exist yet
        cur.execute("PRAGMA table_info(analyzed_ideas)")
        cols = {row["name"] for row in cur.fetchall()}
        if "competition_level" not in cols:
            cur.execute("ALTER TABLE analyzed_ideas ADD COLUMN competition_level TEXT NOT NULL DEFAULT 'Chưa kiểm chứng'")
        if "competition_proof" not in cols:
            cur.execute("ALTER TABLE analyzed_ideas ADD COLUMN competition_proof TEXT NOT NULL DEFAULT ''")
        self.conn.commit()

    def upsert_signals(self, signals: list[dict[str, Any]]) -> tuple[int, int]:
        cur = self.conn.cursor()
        now = utc_now_iso()
        total = len(signals)
        inserted = 0

        for s in signals:
            sid = s.get("id") or make_signal_id(
                s["source_bot"], s["source_name"], s.get("url") or s["title"]
            )
            cur.execute("SELECT id FROM raw_signals WHERE id = ?", (sid,))
            exists = cur.fetchone() is not None
            meta = json.dumps(s.get("metadata", {}), ensure_ascii=False)
            if not exists:
                cur.execute(
                    """
                    INSERT INTO raw_signals (
                        id, source_bot, source_name, signal_type, market,
                        platform_hint, title, summary, url, engagement_score,
                        metadata_json, collected_at, analyzed
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0)
                    """,
                    (
                        sid,
                        s["source_bot"],
                        s["source_name"],
                        s.get("signal_type", "general"),
                        s.get("market", "US"),
                        s.get("platform_hint", "Android"),
                        s["title"][:300],
                        s.get("summary", "")[:2500],
                        s.get("url", ""),
                        float(s.get("engagement_score", 0)),
                        meta,
                        now,
                    ),
                )
                inserted += 1
            else:
                cur.execute(
                    """
                    UPDATE raw_signals
                    SET engagement_score = MAX(engagement_score, ?),
                        summary = CASE WHEN length(?) > length(summary) THEN ? ELSE summary END,
                        metadata_json = ?
                    WHERE id = ?
                    """,
                    (
                        float(s.get("engagement_score", 0)),
                        s.get("summary", "")[:2500],
                        s.get("summary", "")[:2500],
                        meta,
                        sid,
                    ),
                )
        self.conn.commit()
        return total, inserted

    def get_unanalyzed_signals(self, limit: int = 80) -> list[dict[str, Any]]:
        cur = self.conn.cursor()
        cur.execute(
            """
            SELECT * FROM raw_signals
            WHERE analyzed = 0
            ORDER BY
                CASE signal_type
                    WHEN 'broken_wall_goldmine' THEN 1
                    WHEN 'chrome_extension_gap' THEN 2
                    WHEN 'ios_proven_demand_gap' THEN 3
                    WHEN 'ios_proven_weak_android' THEN 4
                    WHEN 'open_wall_opportunity' THEN 5
                    WHEN 'github_wrapper_candidate' THEN 6
                    WHEN 'reddit_missing_app_request' THEN 7
                    ELSE 8
                END ASC,
                engagement_score DESC,
                collected_at DESC
            LIMIT ?
            """,
            (limit,),
        )
        rows = []
        for r in cur.fetchall():
            d = dict(r)
            d["metadata"] = json.loads(d.pop("metadata_json") or "{}")
            rows.append(d)
        return rows

    def mark_signals_analyzed(self, signal_ids: list[str]) -> None:
        if not signal_ids:
            return
        cur = self.conn.cursor()
        cur.executemany(
            "UPDATE raw_signals SET analyzed = 1 WHERE id = ?",
            [(sid,) for sid in signal_ids],
        )
        self.conn.commit()

    def upsert_ideas(self, ideas: list[dict[str, Any]]) -> int:
        cur = self.conn.cursor()
        now = utc_now_iso()
        saved = 0
        for idea in ideas:
            title = (idea.get("title") or "").strip()
            if not title:
                continue
            iid = idea.get("id") or hashlib.sha256(
                f"{title.lower()}|{idea.get('platform', 'Android').lower()}".encode("utf-8")
            ).hexdigest()[:18]
            cur.execute("SELECT id, created_at FROM analyzed_ideas WHERE id = ?", (iid,))
            row = cur.fetchone()
            created_at = row["created_at"] if row else now

            cur.execute(
                """
                INSERT INTO analyzed_ideas (
                    id, title, tagline, platform, opportunity_type, market,
                    source_bot, source_name, source_url, source_signal_ids,
                    pain_summary, customer_quotes_json, clone_strategy,
                    mvp_features_json, monetization_model, tech_stack,
                    aso_seo_keywords_json, risks,
                    competition_level, competition_proof,
                    score_total, score_pain, score_money, score_mvp,
                    score_competition, score_clone, created_at, updated_at
                ) VALUES (
                    ?, ?, ?, ?, ?, ?,
                    ?, ?, ?, ?,
                    ?, ?, ?,
                    ?, ?, ?,
                    ?, ?,
                    ?, ?,
                    ?, ?, ?, ?,
                    ?, ?, ?, ?
                )
                ON CONFLICT(id) DO UPDATE SET
                    tagline = excluded.tagline,
                    pain_summary = excluded.pain_summary,
                    customer_quotes_json = excluded.customer_quotes_json,
                    clone_strategy = excluded.clone_strategy,
                    mvp_features_json = excluded.mvp_features_json,
                    monetization_model = excluded.monetization_model,
                    tech_stack = excluded.tech_stack,
                    aso_seo_keywords_json = excluded.aso_seo_keywords_json,
                    risks = excluded.risks,
                    competition_level = excluded.competition_level,
                    competition_proof = excluded.competition_proof,
                    score_total = excluded.score_total,
                    score_competition = excluded.score_competition,
                    updated_at = excluded.updated_at
                """,
                (
                    iid,
                    title[:160],
                    (idea.get("tagline") or "")[:240],
                    idea.get("platform", "Android App"),
                    idea.get("opportunity_type", "Ngách Siêu Hẹp"),
                    idea.get("market", "Global + VN"),
                    idea.get("source_bot", "store_clone_bot"),
                    idea.get("source_name", ""),
                    idea.get("source_url", ""),
                    json.dumps(idea.get("source_signal_ids", []), ensure_ascii=False),
                    idea.get("pain_summary", ""),
                    json.dumps(idea.get("customer_quotes", []), ensure_ascii=False),
                    idea.get("clone_strategy", ""),
                    json.dumps(idea.get("mvp_features", []), ensure_ascii=False),
                    idea.get("monetization_model", ""),
                    idea.get("tech_stack", ""),
                    json.dumps(idea.get("aso_seo_keywords", []), ensure_ascii=False),
                    idea.get("risks", ""),
                    idea.get("competition_level", "Chưa kiểm chứng"),
                    idea.get("competition_proof", ""),
                    int(idea.get("score_total", 70)),
                    int(idea.get("score_pain", 14)),
                    int(idea.get("score_money", 14)),
                    int(idea.get("score_mvp", 14)),
                    int(idea.get("score_competition", 14)),
                    int(idea.get("score_clone", 14)),
                    created_at,
                    now,
                ),
            )
            saved += 1
        self.conn.commit()
        return saved

    def get_all_ideas(self, limit: int = 300) -> list[dict[str, Any]]:
        cur = self.conn.cursor()
        cur.execute(
            """
            SELECT * FROM analyzed_ideas
            ORDER BY score_total DESC, updated_at DESC
            LIMIT ?
            """,
            (limit,),
        )
        results = []
        for r in cur.fetchall():
            d = dict(r)
            d["source_signal_ids"] = json.loads(d.pop("source_signal_ids") or "[]")
            d["customer_quotes"] = json.loads(d.pop("customer_quotes_json") or "[]")
            d["mvp_features"] = json.loads(d.pop("mvp_features_json") or "[]")
            d["aso_seo_keywords"] = json.loads(d.pop("aso_seo_keywords_json") or "[]")
            results.append(d)
        return results

    def get_recent_signals(self, limit: int = 180) -> list[dict[str, Any]]:
        cur = self.conn.cursor()
        cur.execute(
            """
            SELECT * FROM raw_signals
            ORDER BY collected_at DESC, engagement_score DESC
            LIMIT ?
            """,
            (limit,),
        )
        rows = []
        for r in cur.fetchall():
            d = dict(r)
            d["metadata"] = json.loads(d.pop("metadata_json") or "{}")
            rows.append(d)
        return rows

    def log_run(
        self,
        bots_run: list[str],
        signals_fetched: int,
        signals_new: int,
        ideas_created: int,
        status: str = "ok",
        notes: str = "",
    ) -> None:
        cur = self.conn.cursor()
        cur.execute(
            """
            INSERT INTO run_history (
                run_date, bots_run, signals_fetched, signals_new, ideas_created, status, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                utc_now_iso(),
                ",".join(bots_run),
                signals_fetched,
                signals_new,
                ideas_created,
                status,
                notes[:500],
            ),
        )
        self.conn.commit()

    def get_run_history(self, limit: int = 20) -> list[dict[str, Any]]:
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM run_history ORDER BY id DESC LIMIT ?", (limit,))
        return [dict(r) for r in cur.fetchall()]

    def close(self) -> None:
        self.conn.close()
