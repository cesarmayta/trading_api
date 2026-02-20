# Trading API - Clean Architecture + SOLID

API REST para gestionar stocks y consultar precios de cierre desde Yahoo Finance.

## Estructura por capas

```text
app/
  main.py
  core/
    config.py
  domain/
    entities/
      stock.py
    repositories/
      stock_repository.py
  application/
    dto/
      stock_dto.py
    use_cases/
      stock_use_cases.py
  infrastructure/
    database/
      base.py
      session.py
      models.py
    repositories/
      sqlalchemy_stock_repository.py
    external/
      yahoo_finance_provider.py
  presentation/
    api/
      dependencies.py
      stock_router.py
    schemas/
      stock_schema.py
  create_tables.py
```

## Detalle de capas

- Domain:
  - Contiene la entidad `Stock` y las interfaces (`StockRepository`, `MarketDataProvider`).
  - No depende de frameworks, DB ni servicios externos.

- Application:
  - Contiene DTOs y casos de uso (`Create/Get/List/Update/Delete`).
  - Orquesta reglas del negocio y usa abstracciones del dominio.

- Infrastructure:
  - Implementa detalles técnicos.
  - `database/models.py`: modelo SQLAlchemy para PostgreSQL con campos `id`, `stock`, `date`, `close_price`.
  - `repositories/sqlalchemy_stock_repository.py`: implementación del repositorio.
  - `external/yahoo_finance_provider.py`: integración con Yahoo Finance (`yfinance`).

- Presentation:
  - Expone API REST con FastAPI.
  - Define schemas de entrada/salida y rutas HTTP.

## SOLID aplicado

- SRP: cada clase tiene una sola responsabilidad (casos de uso, repositorio, proveedor externo, router).
- OCP: se pueden agregar nuevos proveedores/repositorios sin modificar casos de uso.
- LSP: cualquier implementación de `StockRepository` o `MarketDataProvider` puede sustituirse.
- ISP: interfaces pequeñas enfocadas (`StockRepository`, `MarketDataProvider`).
- DIP: Application depende de abstracciones del dominio, no de implementaciones concretas.

## Endpoints REST

- `POST /api/v1/stocks` crea un stock.
  - Si no envías `close_price`, consulta Yahoo Finance con `stock` y `date`.
- `GET /api/v1/stocks/{stock_id}` obtiene stock por id.
- `GET /api/v1/stocks` lista todos los stocks.
- `PUT /api/v1/stocks/{stock_id}` actualiza stock.
- `DELETE /api/v1/stocks/{stock_id}` elimina stock.

## Instalación y ejecución

1. Crear entorno virtual e instalar dependencias:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Configurar variables de entorno:

```bash
cp .env.example .env
```

3. Crear tablas en PostgreSQL:

```bash
python -m app.create_tables
```

4. Ejecutar API:

```bash
uvicorn app.main:app --reload
```

5. Documentación:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
