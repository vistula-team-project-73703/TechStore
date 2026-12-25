# TechStore

Student ID 73703  
Partner ID SECOND_ID

[Live application](APP_URL) · [Partner application](PARTNER_URL) · [Partner repository](PARTNER_REPO)

TechStore lets users add, view, edit and delete electronics in its own SQLite database. The second table shows products from DigitalStore. If the partner API is offline, local products are still available.

## REST API

`GET /api/products` returns only local products. Prices are in PLN.

```bash
curl http://127.0.0.1:5001/api/products
```

Example response after adding a product

```json
[{"id": 1, "name": "Keyboard", "price": 149.0}]
```

## Architecture

```mermaid
flowchart LR
    TDB[(tech.db)] <--> T[TechStore]
    T -->|GET /api/products| D[DigitalStore]
    D -->|GET /api/products| T
    D <--> DDB[(digital.db)]
```

## Local setup

Use Python 3.10 or later. Run these commands in each repository in separate terminals.

```bash
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5001/ and add a product in each store. Refresh the pages to see both lists.

## Screenshot

![Local and external products](screenshot.png)
