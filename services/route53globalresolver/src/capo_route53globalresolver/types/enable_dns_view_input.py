"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#EnableDNSViewInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.resource_id


class EnableDNSViewInput(TypedDict, closed=True):
    dns_view_id: "capo_route53globalresolver.types.resource_id.ResourceId"
    """<p>The unique identifier of the DNS view to enable.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EnableDNSViewInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> EnableDNSViewInput:
    out: EnableDNSViewInput = {}  # type: ignore[typeddict-item]
    if data.get("dnsViewId") is not None:
        out["dns_view_id"] = data["dnsViewId"]
    else:
        out["dns_view_id"] = ""
    return out
