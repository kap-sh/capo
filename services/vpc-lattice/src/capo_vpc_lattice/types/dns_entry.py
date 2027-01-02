"""Generated from Smithy shape ``com.amazonaws.vpclattice#DnsEntry``."""

from typing_extensions import NotRequired, TypedDict


class DnsEntry(TypedDict, closed=True):
    domain_name: NotRequired["str"]
    """<p>The domain name of the service.</p>"""
    hosted_zone_id: NotRequired["str"]
    """<p>The ID of the hosted zone.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DnsEntry:
    out: DnsEntry = {}  # type: ignore[typeddict-item]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("hostedZoneId") is not None:
        out["hosted_zone_id"] = data["hostedZoneId"]
    return out
