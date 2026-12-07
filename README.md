# NEXCHANGE — Demo Starter

This repository is a **demo-only prototype**. It does not process real payments,
buy/sell vouchers, store voucher codes, or connect to financial providers.

## Included
- Telegram demo bot (Persian starter menu)
- FastAPI health endpoint
- Demo order creation
- Admin-only order list and review endpoint
- SQLite persistence for local/demo testing
- Docker Compose starter

## Run locally
1. Copy `.env.example` to `.env`.
2. Keep `BOT_TOKEN` empty to test the API only, or add your Telegram bot token
   to the private `.env` file to run the demo bot.
3. Run: `docker compose up --build`
4. API health: `/health`
5. API docs: `/docs`

## Admin API
Set `DEMO_ADMIN_KEY` to a long random secret in the private environment.
Send it as the `X-Demo-Admin-Key` header to `/admin/orders`.

## Important
Do not use this prototype for real funds or real voucher fulfillment.
Before any real-money functionality, obtain qualified legal/compliance advice
and use authorized providers with documented APIs. Replace demo storage and
authentication with production-grade services, add audit controls, monitoring,
backups, rate limiting, and transaction reconciliation, then complete security
and load testing.
