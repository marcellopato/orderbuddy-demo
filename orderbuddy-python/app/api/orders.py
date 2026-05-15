from fastapi import APIRouter, Depends, HTTPException, status, Header
from app.models.checkout import CheckoutFormDto, OrderConfirmationDto
from app.services.checkout_service import CheckoutService
from app.models.preview_order import PreviewOrderInput, PreviewOrderResponse
from typing import List, Any, Optional

router = APIRouter(prefix="/order-app", tags=["orders"])

@router.get("/restaurants/{restaurantId}")
async def get_restaurant(restaurantId: str, service: CheckoutService = Depends()):
    result = await service.get_restaurant(restaurantId)
    return {"data": result}

@router.get("/restaurants/{restaurantId}/locations/{locationId}")
async def get_location(restaurantId: str, locationId: str, service: CheckoutService = Depends()):
    result = await service.get_location(restaurantId, locationId)
    return {"data": result}

@router.get("/restaurants/origins/{originId}")
async def get_origin(originId: str, service: CheckoutService = Depends()):
    result = await service.get_origin(originId)
    return {"data": result}

@router.get("/restaurants/{restaurantId}/locations/{locationId}/menus")
async def get_menus(restaurantId: str, locationId: str, service: CheckoutService = Depends()):
    result = await service.get_menus(restaurantId, locationId)
    return {"data": result}

@router.get("/restaurants/{restaurantId}/locations/{locationId}/menus/{menuId}")
async def get_menu(restaurantId: str, locationId: str, menuId: str, service: CheckoutService = Depends()):
    result = await service.get_menu_detail(menuId)
    return {"data": result}

@router.post("/checkout", response_model=OrderConfirmationDto)
async def checkout(
    dto: CheckoutFormDto,
    checkout_service: CheckoutService = Depends()
):
    is_available = await checkout_service.validate_menu_item_availability(dto.menuId, dto.items)
    if not is_available:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="One or more items are not available"
        )
    
    try:
        result = await checkout_service.checkout(dto)
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Checkout failed: {str(e)}"
        )

@router.post("/cart/preview-order")
async def create_preview_order(
    dto: PreviewOrderInput,
    x_request_id: Optional[str] = Header(None, alias="X-Request-ID"),
    checkout_service: CheckoutService = Depends()
):
    try:
        result = await checkout_service.create_preview_order(dto, x_request_id)
        return {"data": result}
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Preview order creation failed: {str(e)}"
        )
