from __future__ import annotations

import asyncio
from datetime import datetime
from typing import Annotated, Any

import httpx
from fastapi import FastAPI, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from .adapters.gansar import BitcoinSummary, BitcoinTransaction, SupportedChains, TransactionPage
from .evidence import Model
from .inputs import BitcoinInput

UPSTREAM = "https://mempool.space"


class APIError(Model):
    code: str


class GansarError(Exception):
    def __init__(self, status: int, code: str) -> None:
        super().__init__(code)
        self.status = status
        self.code = code


class ServiceHealth(Model):
    status: str


def _gansar():
    try:
        from app.attribution.normalize import canonical_address
        from app.sources.bitcoin_mempool import BitcoinMempoolSource
    except ImportError:
        raise GansarError(503, "gansar-not-installed") from None
    return canonical_address, BitcoinMempoolSource


async def address_report(address: str) -> tuple[str, Any]:
    try:
        value = BitcoinInput(value=address).value
    except ValidationError:
        raise GansarError(422, "invalid-bitcoin-address") from None
    normalize, source_class = _gansar()
    value = normalize("btc", value)
    if not value:
        raise GansarError(422, "invalid-bitcoin-address")
    try:
        async with asyncio.timeout(22):
            report = await source_class(timeout_seconds=6).fetch(value)
    except TimeoutError:
        raise GansarError(504, "upstream-timeout") from None
    except (httpx.HTTPError, ValueError, TypeError, KeyError, OSError):
        raise GansarError(502, "upstream-error") from None
    if not report.bitcoin and not report.transactions:
        raise GansarError(502, "upstream-unavailable")
    return value, report


api = FastAPI(
    title="Gansar Read-only API",
    version="0.1.0",
    responses={status: {"model": APIError} for status in (422, 429, 502, 503, 504)},
)
_slots = asyncio.Semaphore(2)


async def _bounded_report(address: str) -> tuple[str, Any]:
    try:
        await asyncio.wait_for(_slots.acquire(), timeout=0.1)
    except TimeoutError:
        raise GansarError(429, "busy") from None
    try:
        return await address_report(address)
    finally:
        _slots.release()


@api.exception_handler(GansarError)
async def service_error(_: Request, error: GansarError) -> JSONResponse:
    headers = {"Retry-After": "1"} if error.status == 429 else None
    return JSONResponse({"code": error.code}, status_code=error.status, headers=headers)


@api.exception_handler(RequestValidationError)
async def invalid_request(_: Request, _error: RequestValidationError) -> JSONResponse:
    return JSONResponse({"code": "invalid-request"}, status_code=422)


@api.get("/health", response_model=ServiceHealth, operation_id="gansar_health")
async def health() -> ServiceHealth:
    _gansar()
    return ServiceHealth(status="ready")


@api.get("/v1/chains", response_model=SupportedChains, operation_id="gansar_get_supported_chains")
async def chains() -> SupportedChains:
    _gansar()
    return SupportedChains(chains=["btc"])


@api.get(
    "/v1/bitcoin/addresses/{address}",
    response_model=BitcoinSummary,
    operation_id="gansar_analyze_address",
)
async def summary(address: str) -> BitcoinSummary:
    address, report = await _bounded_report(address)
    balance = report.bitcoin.get("balance_sats")
    count = report.bitcoin.get("tx_count") if balance is not None else None
    if balance is None and count is None:
        raise GansarError(502, "incomplete-address")
    return BitcoinSummary(
        address=address,
        source_url=f"{UPSTREAM}/address/{address}",
        balance_sats=balance,
        tx_count=count,
        partial=bool(report.bitcoin.get("partial") or report.errors or report.warnings),
    )


@api.get(
    "/v1/bitcoin/addresses/{address}/transactions",
    response_model=TransactionPage,
    operation_id="gansar_get_transactions",
)
async def transactions(
    address: str,
    limit: Annotated[int, Query(ge=1, le=25)] = 5,
    offset: Annotated[int, Query(ge=0, le=99)] = 0,
) -> TransactionPage:
    address, report = await _bounded_report(address)
    records = {record.tx_hash: record for record in report.transactions}
    ordered = sorted(
        records.values(),
        key=lambda item: (
            item.timestamp is None,
            item.timestamp or datetime.min,
            item.tx_hash,
        ),
        reverse=True,
    )
    window = min(100, len(ordered))
    end = offset + limit
    tx_count = report.bitcoin.get("tx_count")
    partial = bool(
        report.bitcoin.get("partial")
        or report.errors
        or report.warnings
        or tx_count is None
        or tx_count > window
    )
    page = []
    for item in ordered[offset : min(window, end)]:
        net_sats = _net_sats(item.inputs, item.outputs)
        page.append(
            BitcoinTransaction(
                txid=item.tx_hash,
                source_url=f"{UPSTREAM}/tx/{item.tx_hash}",
                direction=item.direction,
                net_sats=net_sats,
                timestamp=item.timestamp,
                confirmed=item.raw.get("confirmed") is True,
            )
        )
    return TransactionPage(
        address=address,
        transactions=page,
        offset=offset,
        next_offset=end if end < window else None,
        partial=partial,
    )


def _net_sats(inputs: list[dict], outputs: list[dict]) -> int | None:
    spent = [item["value_sats"] for item in inputs if item.get("target")]
    received = [item["value_sats"] for item in outputs if item.get("target")]
    return sum(received) - sum(spent) if spent or received else None


try:
    from app.agent_api import InvestigationError, handle_investigation_error, router
except ModuleNotFoundError as error:
    if error.name not in {"app", "app.agent_api"}:
        raise
else:
    api.add_exception_handler(InvestigationError, handle_investigation_error)
    api.include_router(router)
