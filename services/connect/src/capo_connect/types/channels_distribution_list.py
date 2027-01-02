"""Generated from Smithy shape ``com.amazonaws.connect#ChannelsDistributionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.channels_distribution

ChannelsDistributionList: TypeAlias = list[
    "capo_connect.types.channels_distribution.ChannelsDistribution"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelsDistributionList) -> list:
    import capo_connect.types.channels_distribution

    out: list = []
    for item in value:
        out.append(capo_connect.types.channels_distribution._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ChannelsDistributionList:
    import capo_connect.types.channels_distribution

    out: ChannelsDistributionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.channels_distribution._deserialize_json(item))
    return out
