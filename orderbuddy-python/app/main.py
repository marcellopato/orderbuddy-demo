from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import socketio
from app.db.mongodb import connect_to_mongo, close_mongo_connection
from app.api import orders, auth, payments, menu_app

# Initialize Socket.io
sio = socketio.AsyncServer(async_mode='asgi', cors_allowed_origins='*')

app = FastAPI(title="OrderBuddy Checkout API Migration")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@sio.event
async def connect(sid, environ):
    print(f"Client connected: {sid}")

@sio.event
async def disconnect(sid):
    print(f"Client disconnected: {sid}")

@sio.on("order_joined")
async def handle_order_joined(sid, data):
    print(f"Order joined: {data}")
    # Join a room for this order to receive updates
    order_id = data.get("orderId")
    if order_id:
        sio.enter_room(sid, order_id)
        await sio.emit("order_update", {"status": "joined", "orderId": order_id}, room=sid)

@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()

app.include_router(orders.router)
app.include_router(auth.router)
app.include_router(payments.router)
app.include_router(menu_app.router)

@app.get("/")
async def root():
    return {"message": "OrderBuddy Checkout API (Python/FastAPI) - VERSION 2"}

# Wrap FastAPI with Socket.io ASGI app
app = socketio.ASGIApp(sio, app)
