from __future__ import annotations

import asyncio
import json
import logging
import os
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from typing import Any

import httpx


class ProviderError(Exception):
    def __init__(
        self, code: str, *, status: int | None = None, retry_after: int | None = None
    ) -> None:
        super().__init__(code)
        self.code = code
        self.status = status
        self.retry_after = retry_after


def env_key(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ProviderError("missing-api-key")
    return value


def quiet_transport_logs() -> None:
    # Some documented provider credentials travel in query parameters.
    # HTTPX INFO logs complete request URLs and HTTPCore DEBUG logs wire events.
    for name in ("httpx", "httpcore"):
        logging.getLogger(name).setLevel(logging.WARNING)


def retry_seconds(value: str) -> int | None:
    if value.isascii() and value.isdigit() and len(value) <= 10:
        return int(value)
    try:
        delta = parsedate_to_datetime(value) - datetime.now(UTC)
    except (ValueError, TypeError, OverflowError):
        return None
    return max(0, int(delta.total_seconds()))


async def request_json(
    client: httpx.AsyncClient,
    url: str,
    *,
    params: dict | None = None,
    headers: dict | None = None,
    body: dict | None = None,
    empty_404: bool = False,
    max_bytes: int = 2_000_000,
    timeout: float = 15,
) -> Any:
    try:
        async with (
            asyncio.timeout(timeout),
            client.stream(
                "POST" if body is not None else "GET",
                url,
                params=params,
                headers=headers,
                json=body,
                follow_redirects=False,
                timeout=httpx.Timeout(timeout, connect=min(timeout, 5)),
            ) as response,
        ):
            status = response.status_code
            if status == 404 and empty_404:
                return None
            if not response.is_success:
                code = {
                    400: "invalid-request",
                    401: "unauthorized",
                    403: "forbidden",
                    404: "not-found",
                    422: "invalid-request",
                    429: "rate-limited",
                }.get(status, "upstream-error")
                if status == 403 and response.headers.get("x-ratelimit-remaining") == "0":
                    code = "rate-limited"
                retry_after = retry_seconds(response.headers.get("retry-after", ""))
                reset = response.headers.get("x-ratelimit-reset", "")
                if (
                    code == "rate-limited"
                    and retry_after is None
                    and reset.isascii()
                    and reset.isdecimal()
                    and len(reset) <= 10
                ):
                    retry_after = max(0, int(reset) - int(datetime.now(UTC).timestamp()))
                raise ProviderError(code, status=status, retry_after=retry_after)
            data = bytearray()
            async for chunk in response.aiter_bytes(chunk_size=65_536):
                if len(data) + len(chunk) > max_bytes:
                    raise ProviderError("response-too-large")
                data.extend(chunk)
            return json.loads(data)
    except (TimeoutError, httpx.TimeoutException):
        raise ProviderError("timeout") from None
    except httpx.InvalidURL:
        raise ProviderError("invalid-endpoint") from None
    except httpx.HTTPError:
        raise ProviderError("transport-error") from None
    except (ValueError, RecursionError):
        raise ProviderError("invalid-response") from None


def as_dict(value: object) -> dict:
    if not isinstance(value, dict):
        raise ProviderError("invalid-response")
    return value


def as_list(value: object) -> list:
    if not isinstance(value, list):
        raise ProviderError("invalid-response")
    return value
