# Contributing / Como contribuir

1. Open an issue before large changes. / Abra uma issue antes de mudanças grandes.
2. Run the checks before opening a pull request:
   - `ruff check services tests`
   - `pytest tests/unit`
   - `docker compose up -d --build` and, with the stack running, `pytest tests/integration`
3. Write the failing test first, then the fix. Money-moving code (PIX, boleto, wire, cards, loans) needs tests.
4. Never commit `.env` files, real keys, certificates, customer data or real CPF/CNPJ. Use the `*.example` files.

By contributing you agree your work is released under the project license (AGPL-3.0; see README for the commercial
license).
