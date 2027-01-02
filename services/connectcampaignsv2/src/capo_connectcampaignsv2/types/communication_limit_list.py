"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#CommunicationLimitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.communication_limit

CommunicationLimitList: TypeAlias = list[
    "capo_connectcampaignsv2.types.communication_limit.CommunicationLimit"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CommunicationLimitList) -> list:
    import capo_connectcampaignsv2.types.communication_limit

    out: list = []
    for item in value:
        out.append(
            capo_connectcampaignsv2.types.communication_limit._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> CommunicationLimitList:
    import capo_connectcampaignsv2.types.communication_limit

    out: CommunicationLimitList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connectcampaignsv2.types.communication_limit._deserialize_json(item)
        )
    return out
