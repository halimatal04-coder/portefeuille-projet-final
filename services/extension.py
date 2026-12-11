import csv
import io
from datetime import datetime
from typing import Optional
from dependencies.database import get_db_connection


def _parse_date(date_str: Optional[str], is_end: bool = False) -> Optional[datetime]:
    if not date_str:
        return None
    dt = datetime.fromisoformat(date_str.strip())
    if len(date_str.strip()) == 10 and is_end:
        return dt.replace(hour=23, minute=59, second=59, microsecond=999999)
    return dt


def export_account_transactions_csv(
    account_id: int,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
) -> str:
    """Récupère les transactions d'un compte (filtrées par période) et retourne un CSV."""
    start_dt = _parse_date(start_date, is_end=False)
    end_dt = _parse_date(end_date, is_end=True)

    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        # Adapte 'transactions' et les noms de colonnes selon ton schéma SQLite
        cursor.execute(
            "SELECT * FROM transactions WHERE account_id = ? ORDER BY created_at DESC",
            (account_id,),
        )
        rows = cursor.fetchall()
    finally:
        conn.close()

    output = io.StringIO()
    writer = csv.writer(output, delimiter=";")

    if not rows:
        writer.writerow(["message"])
        writer.writerow(["Aucune transaction trouvée pour la période demandée."])
        return output.getvalue()

    columns = rows[0].keys()
    writer.writerow(columns)

    for row in rows:
        created_raw = row["created_at"] if "created_at" in columns else None
        if created_raw and (start_dt or end_dt):
            try:
                created_dt = datetime.fromisoformat(str(created_raw).replace(" ", "T"))
                if start_dt and created_dt < start_dt:
                    continue
                if end_dt and created_dt > end_dt:
                    continue
            except ValueError:
                pass
        writer.writerow([row[col] for col in columns])

    return "\ufeff" + output.getvalue()