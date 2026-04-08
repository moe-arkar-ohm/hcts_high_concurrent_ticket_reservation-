import redis.asyncio as redis
import uuid

# Connect to the Redis container we spun up earlier
redis_client = redis.Redis(host='localhost', port=6379, decode_responses=True)

class ReservationService:
    LOCK_EXPIRE_SECONDS = 300 # 5 minutes

    @staticmethod
    async def lock_seat(seat_id: int, user_id: int) -> bool:
        """
        Attempts to securely lock a seat for a specific user using Redis.
        Returns True if successful, False if the seat is already taken.
        """
        # We create a unique key for this specific seat
        lock_key = f"seat_lock:{seat_id}"
        
        # The value is who holds the lock (the user_id)
        lock_value = str(user_id)

        # SET NX (Not Exists) EX (Expire in seconds)
        # This is an ATOMIC operation. It is impossible for two users to get True.
        acquired = await redis_client.set(
            name=lock_key,
            value=lock_value,
            nx=True,
            ex=ReservationService.LOCK_EXPIRE_SECONDS
        )

        return bool(acquired)

    @staticmethod
    async def release_seat(seat_id: int, user_id: int) -> bool:
        """
        Releases the lock early if the user cancels or payment fails.
        """
        # ... We will implement this safely later using a Lua script!
        pass