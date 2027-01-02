"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfChannelEgressEndpoint``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.channel_egress_endpoint

__listOfChannelEgressEndpoint: TypeAlias = list[
    "capo_medialive.types.channel_egress_endpoint.ChannelEgressEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfChannelEgressEndpoint:
    import capo_medialive.types.channel_egress_endpoint

    out: __listOfChannelEgressEndpoint = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.channel_egress_endpoint._deserialize_json(item))
    return out
