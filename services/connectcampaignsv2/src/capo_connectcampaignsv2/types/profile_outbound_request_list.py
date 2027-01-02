"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#ProfileOutboundRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.profile_outbound_request

ProfileOutboundRequestList: TypeAlias = list[
    "capo_connectcampaignsv2.types.profile_outbound_request.ProfileOutboundRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProfileOutboundRequestList) -> list:
    import capo_connectcampaignsv2.types.profile_outbound_request

    out: list = []
    for item in value:
        out.append(
            capo_connectcampaignsv2.types.profile_outbound_request._serialize_json(item)
        )
    return out
