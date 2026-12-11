from fastapi import APIRouter, Depends, HTTPException, status
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
templates = Jinja2Templates(directory="templates")

from typing import Optional
from fastapi.responses import Response
from services.extension import export_account_transactions_csv
from models.account import AccountCreate
from models.custom import CustomUser
from repositories.account import (
    create_account, 
    get_account_by_id, 
    get_my_accounts,
    remove_account
    )
from auth.user import get_current_user

router = APIRouter(
    tags=["Account Management"],
    prefix="/accounts"
)

@router.post("/create")
def create_account_endpoint(account: AccountCreate, current_user: CustomUser = Depends(get_current_user)):
    """
    Choose 'savings' or 'checking' as account_type when creating an account."""
    if account.user_id != current_user.user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You can only create accounts for yourself.")
    
    new_account = create_account(account)
    return {"message": "Account created successfully", "data": new_account}

@router.get("/all")
def get_my_accounts_endpoints(current_user: CustomUser = Depends(get_current_user)):
    accounts = get_my_accounts(current_user.user_id)
    return {"message": "Account list", "data": accounts}


@router.get("/{account_id}")
def get_account_by_id_endpoint(account_id: int, current_user: CustomUser = Depends(get_current_user)):
    account = get_account_by_id(account_id)
    
    if account is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")
    
    if account.user_id != current_user.user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You can only access your own accounts.")
    
    return {"message": "Account retrieved successfully", "data": account}


@router.delete("/{account_id}")
def remove_user_account(account_id: int, current_user: CustomUser = Depends(get_current_user)):
    account = get_account_by_id(account_id)

    if account is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")
        
    if account.user_id != current_user.user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You can only access your own accounts.")

    remove_account(current_user.user_id, account_id)

    return {"message": "Account delete successfully", "data": None}
    


@router.get("/{account_id}/export-csv")
def export_transactions_csv_endpoint(
    account_id: int,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    current_user: CustomUser = Depends(get_current_user),
):
    account = get_account_by_id(account_id)
    if account is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account not found",
        )
    if account.user_id != current_user.user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only export transactions for your own accounts",
        )

    csv_content = export_account_transactions_csv(
        account_id=account_id,
        start_date=start_date,
        end_date=end_date,
    )
    filename = f"transactions_account_{account_id}.csv"
    return Response(
        content=csv_content,
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )

@router.get("/{account_id}/releve", response_class=HTMLResponse)
def get_account_statement_html(
    account_id: int,
    request: Request,
    current_user=Depends(get_current_user),
):
    account = get_account_by_id(account_id)
    if account is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account not found",
        )
    if account.user_id != current_user.user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only view statements for your own accounts",
        )

    transactions = []  # ou ta fonction de récupération des transactions du compte

    return templates.TemplateResponse(
        request=request,
        name="releve.html",
        context={
            "request": request,
            "account": account,
            "transactions": transactions,
        },
    )