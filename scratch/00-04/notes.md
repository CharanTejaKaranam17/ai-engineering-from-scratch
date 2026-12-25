# Phase 00, Lesson 04 — APIs & Keys

## Environment & Secret Hygiene
- Verified `.gitignore` excludes `.env` (line 32) and `.env.local` (line 33).
- Installed `anthropic==2.25.0` and `python-dotenv==1.2.4` in `.venv`.
- Verified `.env` loading via both `python-dotenv` (`scratch/00-04/api_calls.py`) and built-in Node `loadDotenv()` (`first_api_call.ts`), confirming `.env` never appeared in `git status`.

## Verification Results
- TypeScript `first_api_call.ts` (MOCK mode): succeeded with zero external npm dependencies (`12 in, 28 out` tokens).
- Exercise 3 (Invalid key `401` comparison):
  - Anthropic Python SDK: raises `anthropic.AuthenticationError` (`HTTP 401`), parses JSON body into a Python dict (`error.type == "authentication_error"`, `message == "invalid x-api-key"`).
  - Raw HTTP (`urllib.request`): raises `urllib.error.HTTPError` (`HTTP 401 Unauthorized`) with identical raw JSON error payload.
  - TypeScript (`fetch`): rejects with `anthropic 401` and identical JSON error body.

## Deferred Until Phase 11
- Live paid Anthropic API calls (Exercises 1–2 live response inspection) deferred until Phase 11 per the lesson's Use It schedule.
