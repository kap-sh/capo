"""Generated from Smithy shape ``com.amazonaws.sesv2#DnsSetupTracking``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.dns_setup_subdomain_prefix


class DnsSetupTracking(TypedDict, closed=True):
    subdomain_prefix: (
        "capo_sesv2.types.dns_setup_subdomain_prefix.DnsSetupSubdomainPrefix"
    )
    """<p>The subdomain where the open and click tracking record is published, below the domain identity.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DnsSetupTracking) -> dict:
    out: dict = {}
    out["SubdomainPrefix"] = value["subdomain_prefix"]
    return out


def deserialize_json(data: dict) -> DnsSetupTracking:
    out: DnsSetupTracking = {}  # type: ignore[typeddict-item]
    if data.get("SubdomainPrefix") is not None:
        out["subdomain_prefix"] = data["SubdomainPrefix"]
    else:
        out["subdomain_prefix"] = ""
    return out
