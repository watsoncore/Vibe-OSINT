from __future__ import annotations

import ipaddress
import re
from typing import Annotated, Literal

from pydantic import Field, StringConstraints, field_validator

from .evidence import Entity, Model


def domain_name(value: str) -> str:
    value = value.removesuffix(".").encode("idna").decode("ascii").lower()
    labels = value.split(".")
    if len(value) > 253 or len(labels) < 2 or not labels[-1][0:1].isalpha():
        raise ValueError("expected a registered DNS name")
    if not all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label) for label in labels):
        raise ValueError("invalid DNS label")
    return value


class ProjectInput(Model):
    value: Annotated[str, StringConstraints(min_length=2, max_length=80)]
    limit: int = Field(default=5, ge=1, le=20)

    @field_validator("value")
    @classmethod
    def public_label(cls, value: str) -> str:
        if not any(char.isalnum() for char in value) or any(
            not (char.isalnum() or char in " ._+-") for char in value
        ):
            raise ValueError("expected a project name without search operators")
        return " ".join(value.split())

    def entity(self) -> Entity:
        return Entity(type="public-project", value=self.value)


class RepositoryInput(Model):
    value: Annotated[
        str,
        StringConstraints(
            pattern=r"^[a-zA-Z0-9][a-zA-Z0-9-]{0,38}/[a-zA-Z0-9_][a-zA-Z0-9_.-]{0,99}$"
        ),
    ]

    def entity(self) -> Entity:
        return Entity(type="github-repository", value=self.value.lower())


class ReleasesInput(RepositoryInput):
    limit: int = Field(default=5, ge=1, le=20)
    page: int = Field(default=1, ge=1, le=20)


class DomainInput(Model):
    value: Annotated[str, StringConstraints(min_length=1, max_length=253)]

    @field_validator("value")
    @classmethod
    def normalize(cls, value: str) -> str:
        return domain_name(value)

    def entity(self) -> Entity:
        return Entity(type="domain", value=self.value)


class IPInput(Model):
    value: Annotated[str, StringConstraints(min_length=1, max_length=45)]

    @field_validator("value")
    @classmethod
    def normalize(cls, value: str) -> str:
        address = ipaddress.ip_address(value)
        if "%" in value or not address.is_global or address.is_multicast:
            raise ValueError("expected a global unicast IP address")
        return address.compressed

    def entity(self) -> Entity:
        return Entity(type="ip", value=self.value)


class LEIInput(Model):
    value: Annotated[str, StringConstraints(to_upper=True, pattern=r"^[a-zA-Z0-9]{18}[0-9]{2}$")]

    @field_validator("value")
    @classmethod
    def checksum(cls, value: str) -> str:
        digits = "".join(str(int(char, 36)) for char in value)
        if int(digits) % 97 != 1:
            raise ValueError("invalid LEI checksum")
        return value

    def entity(self) -> Entity:
        return Entity(type="lei", value=self.value)


class BreachCatalogInput(Model):
    value: Literal["latest"] = "latest"

    def entity(self) -> Entity:
        return Entity(type="public-catalog", value="have-i-been-pwned")


class BitcoinInput(Model):
    value: Annotated[
        str,
        StringConstraints(
            pattern=r"^(?:[13][1-9A-HJ-NP-Za-km-z]{25,34}|(?i:bc1[ac-hj-np-z02-9]{11,71}))$",
            max_length=74,
        ),
    ]

    @field_validator("value")
    @classmethod
    def reject_mixed_bech32(cls, value: str) -> str:
        if value.lower().startswith("bc1") and value not in {value.lower(), value.upper()}:
            raise ValueError("mixed-case Bech32 address")
        return value

    def entity(self) -> Entity:
        value = self.value.lower() if self.value.lower().startswith("bc1") else self.value
        return Entity(type="bitcoin-address", value=value)


class BitcoinTransactionsInput(BitcoinInput):
    limit: int = Field(default=5, ge=1, le=25)
    offset: int = Field(default=0, ge=0, le=99)


class TelegramInput(ProjectInput):
    offset: int = Field(default=0, ge=0, le=500)


class OrganizationHandleInput(TelegramInput):
    value: Annotated[str, StringConstraints(pattern=r"^[a-zA-Z0-9][a-zA-Z0-9-]{0,38}$")]

    def entity(self) -> Entity:
        return Entity(type="github-organization", value=self.value.lower())
