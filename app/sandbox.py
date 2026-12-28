from contextlib import closing
from hashlib import sha256
from time import time

from app.db import PROJECT_ROOT, connect, initialize

WORKSPACE_ID = "day2_demo"
DOCUMENT_ID = "doc_proposal"

FIXTURES = (
    ("proposal_v1", 1, PROJECT_ROOT / "fixtures" / "proposal-v1.pdf"),
    ("proposal_v2", 2, PROJECT_ROOT / "fixtures" / "proposal-v2.pdf"),
)


def seed_proposal() -> None:
    now = int(time())

    with closing(connect()) as db, db:
        db.execute(
            """
            INSERT INTO workspaces (id, created_at, expires_at)
            VALUES (?, ?, ?)
            ON CONFLICT (id) DO NOTHING
            """,
            (WORKSPACE_ID, now, now + 3600),
        )
        db.execute(
            """
            INSERT INTO documents (workspace_id, id, name)
            VALUES (?, ?, ?)
            ON CONFLICT (workspace_id, id) DO NOTHING
            """,
            (WORKSPACE_ID, DOCUMENT_ID, "Proposal.pdf"),
        )

        for version_id, revision, path in FIXTURES:
            pdf = path.read_bytes()
            db.execute(
                """
                INSERT INTO document_versions (
                    workspace_id, document_id, id, revision,
                    sha256, pdf_bytes, created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT (workspace_id, document_id, id) DO NOTHING
                """,
                (WORKSPACE_ID, DOCUMENT_ID, version_id, revision,
                 sha256(pdf).hexdigest(), pdf, now),
            )

        db.execute(
            """
            UPDATE documents
            SET current_version_id = ?
            WHERE workspace_id = ? AND id = ?
              AND current_version_id IS NULL
            """,
            ("proposal_v1", WORKSPACE_ID, DOCUMENT_ID),
        )


def verify_proposal() -> None:
    digests = set()

    with closing(connect()) as db:
        for version_id, revision, path in FIXTURES:
            row = db.execute(
                """
                SELECT pdf_bytes, sha256
                FROM document_versions
                WHERE workspace_id = ? AND document_id = ? AND id = ?
                """,
                (WORKSPACE_ID, DOCUMENT_ID, version_id),
            ).fetchone()

            if row is None:
                raise RuntimeError(f"Version {revision} is missing")

            stored_pdf, stored_digest = row
            if sha256(stored_pdf).hexdigest() != stored_digest:
                raise RuntimeError(f"Version {revision} has a digest mismatch")
            if stored_pdf != path.read_bytes():
                raise RuntimeError(f"Version {revision} differs from its fixture")

            digests.add(stored_digest)
            print(f"Version {revision} verified: {stored_digest}")

    if len(digests) != len(FIXTURES):
        raise RuntimeError("The sample PDFs should have different digests")


if __name__ == "__main__":
    initialize()
    seed_proposal()
    verify_proposal()