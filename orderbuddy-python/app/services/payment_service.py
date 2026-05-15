import asyncio
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import httpx
from app.db.mongodb import get_settings

class PaymentGatewayError(Exception):
    """Custom exception for payment gateway failures."""
    pass

class PaymentService:
    def __init__(self):
        self.settings = get_settings()

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((PaymentGatewayError, httpx.RequestError)),
        reraise=True
    )
    async def process_payment(self, amount: float, transaction_token: str):
        """
        Simulates payment processing with EmergePay using resiliency patterns.
        """
        async with httpx.AsyncClient() as client:
            try:
                # This is a simulated call to EmergePay
                # url = f"{self.settings.emergepay_environment_url}/checkout"
                # response = await client.post(url, json={"token": transaction_token, "amount": amount})
                
                # For simulation, let's assume it succeeds
                await asyncio.sleep(0.5)
                return {"status": "success", "transaction_id": "sim_12345"}
                
            except httpx.RequestError as exc:
                raise PaymentGatewayError(f"Network error during payment: {exc}")
