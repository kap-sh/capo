"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#DialRequestList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaigns.types.dial_request

DialRequestList: TypeAlias = list[
    "capo_connectcampaigns.types.dial_request.DialRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DialRequestList) -> list:
    import capo_connectcampaigns.types.dial_request

    out: list = []
    for item in value:
        out.append(capo_connectcampaigns.types.dial_request._serialize_json(item))
    return out


def _redact_sensitive(value: DialRequestList) -> list[Any]:
    import capo_connectcampaigns.types.dial_request

    return [
        capo_connectcampaigns.types.dial_request._redact_sensitive(item)
        for item in value
    ]
