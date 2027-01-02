"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#SuccessfulRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaigns.types.successful_request

SuccessfulRequestList: TypeAlias = list[
    "capo_connectcampaigns.types.successful_request.SuccessfulRequest"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SuccessfulRequestList:
    import capo_connectcampaigns.types.successful_request

    out: SuccessfulRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connectcampaigns.types.successful_request._deserialize_json(item)
        )
    return out
