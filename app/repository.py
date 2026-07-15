import sqlite3

from app.models import Sample


class SampleRepository:
    """CRUD access to the samples table. Persists across process restarts."""

    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn

    def create(self, sample: Sample) -> None:
        try:
            self.conn.execute(
                """
                INSERT INTO samples (sample_id, name, avg_production_time, yield_rate, stock)
                VALUES (?, ?, ?, ?, ?)
                """,
                (sample.sample_id, sample.name, sample.avg_production_time, sample.yield_rate, sample.stock),
            )
            self.conn.commit()
        except sqlite3.IntegrityError as exc:
            raise ValueError(f"Sample already exists: {sample.sample_id}") from exc

    def get(self, sample_id: str) -> Sample:
        row = self.conn.execute(
            "SELECT * FROM samples WHERE sample_id = ?", (sample_id,)
        ).fetchone()
        if row is None:
            raise KeyError(f"Sample not found: {sample_id}")
        return Sample.from_row(row)

    def list_all(self):
        rows = self.conn.execute("SELECT * FROM samples ORDER BY sample_id").fetchall()
        return [Sample.from_row(row) for row in rows]

    def update_stock(self, sample_id: str, stock: int) -> None:
        cursor = self.conn.execute(
            "UPDATE samples SET stock = ? WHERE sample_id = ?", (stock, sample_id)
        )
        self.conn.commit()
        if cursor.rowcount == 0:
            raise KeyError(f"Sample not found: {sample_id}")

    def delete(self, sample_id: str) -> None:
        cursor = self.conn.execute("DELETE FROM samples WHERE sample_id = ?", (sample_id,))
        self.conn.commit()
        if cursor.rowcount == 0:
            raise KeyError(f"Sample not found: {sample_id}")
