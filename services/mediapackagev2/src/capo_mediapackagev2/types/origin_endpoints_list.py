"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#OriginEndpointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.origin_endpoint_list_configuration

OriginEndpointsList: TypeAlias = list[
    "capo_mediapackagev2.types.origin_endpoint_list_configuration.OriginEndpointListConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OriginEndpointsList:
    import capo_mediapackagev2.types.origin_endpoint_list_configuration

    out: OriginEndpointsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackagev2.types.origin_endpoint_list_configuration._deserialize_json(
                item
            )
        )
    return out
