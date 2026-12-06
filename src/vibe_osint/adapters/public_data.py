from __future__ import annotations

from typing import Annotated
from urllib.parse import quote

from pydantic import StringConstraints, field_validator

from ..evidence import Entity, Model
from ..http import ProviderError, as_dict, as_list, request_json
from .base import Collection, Context, required_text, timestamp


class DOIInput(Model):
    value: Annotated[
        str, StringConstraints(pattern=r"^10\.[0-9]{4,9}/[A-Za-z0-9._;()/:+-]+$", max_length=180)
    ]

    @field_validator("value")
    @classmethod
    def safe_doi(cls, value: str) -> str:
        if {"", ".", ".."}.intersection(value.split("/")):
            raise ValueError("Invalid DOI path")
        return value.lower()

    def entity(self) -> Entity:
        return Entity(type="doi", value=self.value)


class EarthquakeEventInput(Model):
    value: Annotated[str, StringConstraints(pattern=r"^[A-Za-z0-9]{4,24}$", to_lower=True)]

    def entity(self) -> Entity:
        return Entity(type="usgs-event", value=self.value)


class RegisterDocumentInput(Model):
    value: Annotated[
        str,
        StringConstraints(
            pattern=r"^(?:C[0-9]+-)?(?:[0-9]{4}|[A-Z]{1,2}[0-9]{2})-[0-9]{3,7}$",
            max_length=24,
        ),
    ]

    def entity(self) -> Entity:
        return Entity(type="federal-register-document", value=self.value)


class WorldBankInput(Model):
    value: Annotated[str, StringConstraints(pattern=r"^[A-Z0-9.]{3,40}:[A-Z0-9]{2,3}:[0-9]{4}$")]

    def entity(self) -> Entity:
        return Entity(type="world-bank-period", value=self.value)


class DNSPolicyInput(Model):
    value: Annotated[
        str, StringConstraints(pattern=r"^[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$", max_length=200)
    ]

    def entity(self) -> Entity:
        return Entity(type="domain", value=self.value.lower())


async def crossref_work(context: Context, data: DOIInput) -> Collection:
    record = await request_json(
        context.client,
        f"https://api.crossref.org/works/{quote(data.value, safe='')}",
        empty_404=True,
    )
    if record is None:
        return Collection()
    message = as_dict(as_dict(record).get("message"))
    if str(message.get("DOI")).lower() != data.value:
        raise ProviderError("invalid-response")
    titles = as_list(message.get("title", []))
    finding = context.observation(
        f"https://doi.org/{data.value}",
        "Crossref returned metadata for the exact registered DOI",
        excerpt=required_text(titles[0], 800) if titles else "",
        metadata={
            key: message[key]
            for key in ("type", "issued", "publisher", "relation", "update-to")
            if key in message
        },
        limitations=["Depositor metadata can reflect a different version or revision date."],
    )
    return Collection([finding])


async def datacite_work(context: Context, data: DOIInput) -> Collection:
    record = await request_json(
        context.client,
        f"https://api.datacite.org/dois/{quote(data.value, safe='')}",
        empty_404=True,
    )
    if record is None:
        return Collection()
    attributes = as_dict(as_dict(as_dict(record).get("data")).get("attributes"))
    if str(attributes.get("doi")).lower() != data.value:
        raise ProviderError("invalid-response")
    related = [
        {
            key: item[key]
            for key in ("relationType", "relatedIdentifierType", "relatedIdentifier")
            if key in item
        }
        for item in map(as_dict, as_list(attributes.get("relatedIdentifiers", []))[:30])
    ]
    finding = context.observation(
        f"https://doi.org/{data.value}",
        "DataCite returned a registered DOI and its version relations",
        metadata={
            "version": attributes.get("version"),
            "publication_year": attributes.get("publicationYear"),
            "related_identifiers": related,
        },
        limitations=["Relationships are depositor assertions until verified at the linked record."],
    )
    return Collection([finding])


async def usgs_event(context: Context, data: EarthquakeEventInput) -> Collection:
    result = await request_json(
        context.client,
        "https://earthquake.usgs.gov/fdsnws/event/1/query",
        params={"format": "geojson", "eventid": data.value},
        empty_404=True,
    )
    if result is None:
        return Collection()
    result = as_dict(result)
    if result.get("id") != data.value:
        raise ProviderError("invalid-response")
    properties = as_dict(result.get("properties"))
    geometry = as_dict(result.get("geometry"))
    coordinates = as_list(geometry.get("coordinates"))
    event_time = properties.get("time")
    if geometry.get("type") != "Point" or len(coordinates) != 3 or type(event_time) is not int:
        raise ProviderError("invalid-response")
    finding = context.observation(
        f"https://earthquake.usgs.gov/earthquakes/eventpage/{data.value}/executive",
        "USGS catalogued a seismic event",
        published_at=timestamp(event_time // 1000),
        metadata={
            "magnitude": properties.get("mag"),
            "magnitude_type": properties.get("magType"),
            "status": properties.get("status"),
            "longitude": coordinates[0],
            "latitude": coordinates[1],
            "depth_km": coordinates[2],
        },
        limitations=["Event parameters can change with review; magnitudes retain their scale."],
    )
    return Collection([finding])


async def federal_document(context: Context, data: RegisterDocumentInput) -> Collection:
    result = await request_json(
        context.client,
        f"https://www.federalregister.gov/api/v1/documents/{data.value}.json",
        empty_404=True,
    )
    if result is None:
        return Collection()
    result = as_dict(result)
    if result.get("document_number") != data.value:
        raise ProviderError("invalid-response")
    finding = context.observation(
        required_text(result.get("html_url"), 2048),
        "Federal Register published a document with this number",
        excerpt=required_text(result.get("title"), 800),
        published_at=timestamp(result.get("publication_date")),
        metadata={
            key: result[key]
            for key in ("type", "document_number", "effective_on", "significant")
            if key in result
        },
        limitations=["Publication metadata and legal effect are distinct fields."],
    )
    return Collection([finding])


async def world_bank_value(context: Context, data: WorldBankInput) -> Collection:
    indicator, economy, year = data.value.split(":")
    route = f"https://api.worldbank.org/v2/country/{economy}/indicator/{indicator}"
    result = as_list(
        await request_json(context.client, route, params={"format": "json", "date": year})
    )
    if len(result) != 2 or not isinstance(result[1], list):
        raise ProviderError("invalid-response")
    findings = []
    for row in map(as_dict, result[1][:10]):
        country_ids = (row.get("countryiso3code"), as_dict(row.get("country")).get("id"))
        if (
            row.get("date") != year
            or as_dict(row.get("indicator")).get("id") != indicator
            or economy not in country_ids
        ):
            continue
        findings.append(
            context.observation(
                f"{route}?format=json&date={year}",
                "World Bank API returned an indicator observation for the period",
                metadata={
                    key: row.get(key)
                    for key in ("value", "unit", "obs_status", "decimal", "countryiso3code")
                },
                limitations=[
                    "Null indicates the observation is unavailable in this series response."
                ],
            )
        )
    return Collection(findings)


async def published_caa(context: Context, data: DNSPolicyInput) -> Collection:
    owner = data.value.lower()
    result = as_dict(
        await request_json(
            context.client,
            "https://dns.google/resolve",
            params={"name": owner, "type": "CAA"},
        )
    )
    if result.get("Status") == 3:
        return Collection()
    if result.get("Status") != 0:
        raise ProviderError("dns-error")
    findings = []
    for row in map(as_dict, as_list(result.get("Answer", []))[:30]):
        if row.get("type") != 257 or str(row.get("name")).rstrip(".").casefold() != owner:
            continue
        record = required_text(row.get("data"), 500)
        findings.append(
            context.observation(
                f"https://dns.google/resolve?name={owner}&type=CAA",
                "Google Public DNS returned a CAA record at this exact owner name",
                key=record,
                excerpt=record,
                metadata={"ttl": row.get("TTL"), "dnssec_ad": result.get("AD")},
                limitations=[
                    "Exact-name result; effective ancestor policy requires a separate check."
                ],
            )
        )
    return Collection(findings)
