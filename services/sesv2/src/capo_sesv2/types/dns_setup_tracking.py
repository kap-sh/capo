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
def _serialize_json(value: DnsSetupTracking) -> dict:
    out: dict = {}
    out["SubdomainPrefix"] = value["subdomain_prefix"]
    return out
