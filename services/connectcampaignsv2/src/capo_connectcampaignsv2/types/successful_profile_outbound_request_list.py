"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#SuccessfulProfileOutboundRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.successful_profile_outbound_request

SuccessfulProfileOutboundRequestList: TypeAlias = list[
    "capo_connectcampaignsv2.types.successful_profile_outbound_request.SuccessfulProfileOutboundRequest"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SuccessfulProfileOutboundRequestList:
    import capo_connectcampaignsv2.types.successful_profile_outbound_request

    out: SuccessfulProfileOutboundRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connectcampaignsv2.types.successful_profile_outbound_request._deserialize_json(
                item
            )
        )
    return out
