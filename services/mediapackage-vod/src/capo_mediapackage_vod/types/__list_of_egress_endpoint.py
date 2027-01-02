"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#__listOfEgressEndpoint``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.egress_endpoint

__listOfEgressEndpoint: TypeAlias = list[
    "capo_mediapackage_vod.types.egress_endpoint.EgressEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfEgressEndpoint:
    import capo_mediapackage_vod.types.egress_endpoint

    out: __listOfEgressEndpoint = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackage_vod.types.egress_endpoint._deserialize_json(item))
    return out
