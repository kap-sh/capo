"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#OutboundRequestList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.outbound_request

OutboundRequestList: TypeAlias = list[
    "capo_connectcampaignsv2.types.outbound_request.OutboundRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OutboundRequestList) -> list:
    import capo_connectcampaignsv2.types.outbound_request

    out: list = []
    for item in value:
        out.append(capo_connectcampaignsv2.types.outbound_request._serialize_json(item))
    return out


def _redact_sensitive(value: OutboundRequestList) -> list[Any]:
    import capo_connectcampaignsv2.types.outbound_request

    return [
        capo_connectcampaignsv2.types.outbound_request._redact_sensitive(item)
        for item in value
    ]
