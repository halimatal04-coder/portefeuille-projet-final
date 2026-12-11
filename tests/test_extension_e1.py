from services.extension import export_account_transactions_csv


def test_export_csv_empty_or_existing_account():
    csv_data = export_account_transactions_csv(account_id=999999)
    assert isinstance(csv_data, str)
    assert len(csv_data) > 0