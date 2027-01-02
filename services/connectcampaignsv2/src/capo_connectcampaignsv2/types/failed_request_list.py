"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#FailedRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.failed_request

FailedRequestList: TypeAlias = list[
    "capo_connectcampaignsv2.types.failed_request.FailedRequest"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedRequestList:
    import capo_connectcampaignsv2.types.failed_request

    out: FailedRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcampaignsv2.types.failed_request._deserialize_json(item))
    return out
