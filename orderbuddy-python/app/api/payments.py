from fastapi import APIRouter, Depends, HTTPException, status, Header
from app.services.checkout_service import CheckoutService
from typing import Optional, Any, Dict
from pydantic import BaseModel

router = APIRouter(prefix="/payments", tags=["payments"])

class CompleteTransactionDto(BaseModel):
    previewOrderId: str
    transactionToken: str

@router.post("/start-transaction/{restaurantId}")
async def start_transaction(
    restaurantId: str,
    x_request_id: Optional[str] = Header(None, alias="X-Request-Id")
):
    # Fake transaction token for testing
    return {"transactionToken": f"fake_token_{restaurantId}"}

@router.post("/complete-transaction")
async def complete_transaction(
    dto: CompleteTransactionDto,
    x_request_id: Optional[str] = Header(None, alias="X-Request-Id"),
    checkout_service: CheckoutService = Depends()
):
    try:
        # In a real app, we would verify the transaction with the payment provider here.
        # For this migration, we'll simulate a successful transaction.
        
        # Convert preview order to a real order
        order_id = await checkout_service.convert_preview_to_order(dto.previewOrderId)
        
        # Mocking the response expected by the frontend
        return {
            "transaction": {
                "resultMessage": "Approved",
                "resultStatus": "true"
            },
            "orderId": order_id
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Payment completion failed: {str(e)}"
        )

@router.post("/place-order-without-payment")
async def place_order_without_payment(
    body: Dict[str, Any],
    checkout_service: CheckoutService = Depends()
):
    preview_order_id = body.get("previewOrderId")
    return {
        "orderId": f"order_{preview_order_id[-6:]}"
    }
