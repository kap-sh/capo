"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#FailedProfileOutboundRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.failed_profile_outbound_request

FailedProfileOutboundRequestList: TypeAlias = list[
    "capo_connectcampaignsv2.types.failed_profile_outbound_request.FailedProfileOutboundRequest"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> FailedProfileOutboundRequestList:
    import capo_connectcampaignsv2.types.failed_profile_outbound_request

    out: FailedProfileOutboundRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connectcampaignsv2.types.failed_profile_outbound_request.deserialize_json(
                item
            )
        )
    return out
