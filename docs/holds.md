# Expiring inventory holds

Local SQLite atomic inventory decrement and expiry restoration. Run `python -m unittest discover -v`. This standalone synthetic example is not integrated with booking.py; tenant authorization, confirmation, idempotency, concurrent stress tests and trusted clock management remain outstanding.
