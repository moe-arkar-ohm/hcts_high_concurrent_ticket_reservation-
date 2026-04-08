from fastapi import FastAPI, HTTPException
from services import ReservationService

app = FastAPI()

@app.post("/reserve/{seat_id}/{user_id}")
async def reserve_seat(seat_id: int, user_id: int):
    success = await ReservationService.lock_seat(seat_id, user_id)
    
    if not success:
        raise HTTPException(status_code=409, detail="Seat is already locked by another user.")
    
    return {"message": "Seat successfully locked for 5 minutes!", "seat_id": seat_id}