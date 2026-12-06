from __future__ import annotations

import ipaddress
from urllib.parse import urlsplit

from ..evidence import Entity, Relationship
from ..http import ProviderError, as_dict, as_list, env_key, request_json
from ..inputs import BreachCatalogInput, DomainInput, IPInput, LEIInput
from .base import Collection, Context, required_text, timestamp

HIBP = "https://haveibeenpwned.com/api/v3"
HIBP_HEADERS = {"user-agent": "Vibe-OSINT/0.1"}


async def hibp_domain_summary(context: Context, data: DomainInput) -> Collection:
    headers = {**HIBP_HEADERS, "hibp-api-key": env_key("VIBE_HIBP_API_KEY")}
    rows = as_list(
        await request_json(
            context.client,
            f"{HIBP}/subscribedDomains",
            headers=headers,
        )
    )
    for row in map(as_dict, rows):
        if row.get("DomainName") != data.value:
            continue
        count = row.get("PwnCount")
        if count is not None and (type(count) is not int or count < 0):
            raise ProviderError("invalid-response")
        claim = "HIBP lists this domain under the authenticated subscription"
        if count is not None:
            claim += f" with {count} affected addresses at the last search"
        return Collection(
            [
                context.observation(
                    "https://haveibeenpwned.com/DomainSearch",
                    claim,
                    metadata={"affected_count": count},
                    limitations=[
                        "Subscription snapshot. Coverage, freshness and plan limits apply."
                    ],
                )
            ]
        )
    raise ProviderError("domain-not-subscribed")


async def hibp_latest(context: Context, data: BreachCatalogInput) -> Collection:
    row = as_dict(await request_json(context.client, f"{HIBP}/latestBreach", headers=HIBP_HEADERS))
    name = required_text(row.get("Name"), 200)
    if not name.isascii() or not all(c.isalnum() or c in "-_" for c in name):
        raise ProviderError("invalid-response")
    return Collection(
        [
            context.observation(
                f"https://haveibeenpwned.com/Breach/{name}",
                f"HIBP lists {name} as its most recently added breach",
                published_at=timestamp(row.get("AddedDate")),
                metadata={
                    "breach_date": row.get("BreachDate"),
                    "pwn_count": row.get("PwnCount"),
                    "data_classes": as_list(row.get("DataClasses"))[:40],
                },
                limitations=["Date added to the catalog can differ from the date of the incident."],
            )
        ]
    )


async def ripe_network(context: Context, data: IPInput) -> Collection:
    url = "https://stat.ripe.net/data/network-info/data.json"
    response = as_dict(await request_json(context.client, url, params={"resource": data.value}))
    payload = as_dict(response.get("data"))
    raw_prefix = payload.get("prefix")
    if not raw_prefix:
        return Collection()
    prefix = ipaddress.ip_network(required_text(raw_prefix, 64))
    if ipaddress.ip_address(data.value) not in prefix:
        raise ProviderError("invalid-response")
    asns = sorted({int(asn) for asn in as_list(payload.get("asns")) if not isinstance(asn, bool)})
    if any(not 0 < asn <= 4_294_967_295 for asn in asns):
        raise ProviderError("invalid-response")
    entity = Entity(type="ip-prefix", value=str(prefix))
    finding = context.observation(
        f"{url}?resource={data.value}",
        f"RIPE RIS observed {prefix} covering {data.value}",
        metadata={"prefix": str(prefix), "origin_asns": asns[:30]},
        limitations=["BGP origin and prefix observation do not establish ownership or location."],
    )
    edge = Relationship(
        subject=context.subject,
        predicate="covered-by",
        object=entity,
        evidence_ids=[finding.id],
    )
    origins = [
        Relationship(
            subject=entity,
            predicate="announced-by",
            evidence_ids=[finding.id],
            object=Entity(type="asn", value=f"AS{asn}"),
        )
        for asn in asns[:30]
    ]
    return Collection([finding], [edge, *origins], partial=len(asns) > 30)


async def rdap_domain(context: Context, data: DomainInput) -> Collection:
    registry = as_dict(
        await request_json(
            context.client,
            "https://data.iana.org/rdap/dns.json",
        )
    )
    tld = data.value.rsplit(".", 1)[-1]
    base = None
    for service in as_list(registry.get("services")):
        names, servers = as_list(service)
        if tld not in as_list(names):
            continue
        for server in as_list(servers):
            url = urlsplit(required_text(server, 2048))
            if (
                url.scheme == "https"
                and url.hostname
                and url.username is None
                and url.port in {None, 443}
                and not url.query
                and not url.fragment
            ):
                base = server.rstrip("/")
                break
        if base:
            break
    if not base:
        raise ProviderError("unavailable-tld")
    url = f"{base}/domain/{data.value}"
    row = await request_json(context.client, url, empty_404=True)
    if row is None:
        return Collection()
    row = as_dict(row)
    reported_name = required_text(row.get("ldhName"), 253)
    if row.get("objectClassName") != "domain" or reported_name.lower() != data.value:
        raise ProviderError("invalid-response")
    events = {
        event["eventAction"]: event["eventDate"]
        for event in map(as_dict, as_list(row.get("events", [])))
        if event.get("eventAction") in {"registration", "expiration", "last changed"}
        and timestamp(event.get("eventDate"))
    }
    return Collection(
        [
            context.observation(
                url,
                f"The delegated RDAP registry reports a registration for {data.value}",
                metadata={"registry_status": as_list(row.get("status", []))[:20], "events": events},
                limitations=[
                    "The response describes the registry record, not the domain operator."
                ],
            )
        ]
    )


async def gleif_record(context: Context, data: LEIInput) -> Collection:
    url = f"https://api.gleif.org/api/v1/lei-records/{data.value}"
    payload = await request_json(context.client, url, empty_404=True)
    if payload is None:
        return Collection()
    record = as_dict(as_dict(payload).get("data"))
    attributes = as_dict(record.get("attributes"))
    if attributes.get("lei") != data.value:
        raise ProviderError("invalid-response")
    profile = as_dict(attributes.get("entity"))
    registration = as_dict(attributes.get("registration"))
    name = required_text(as_dict(profile.get("legalName")).get("name"), 350)
    finding = context.observation(
        url,
        f"GLEIF links {data.value} to the legal name {name}",
        metadata={
            "jurisdiction": profile.get("jurisdiction"),
            "entity_status": profile.get("status"),
            "registration_status": registration.get("status"),
        },
        limitations=["Verify group structure and beneficial ownership in independent filings."],
    )
    edge = Relationship(
        subject=context.subject,
        predicate="registered-legal-name",
        object=Entity(type="legal-name", value=name),
        evidence_ids=[finding.id],
    )
    return Collection([finding], [edge])
