"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfListedGatewayInstance``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.listed_gateway_instance

__listOfListedGatewayInstance: TypeAlias = list[
    "capo_mediaconnect.types.listed_gateway_instance.ListedGatewayInstance"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfListedGatewayInstance:
    import capo_mediaconnect.types.listed_gateway_instance

    out: __listOfListedGatewayInstance = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.listed_gateway_instance._deserialize_json(item)
        )
    return out
