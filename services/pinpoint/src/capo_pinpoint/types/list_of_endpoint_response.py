"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfEndpointResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.endpoint_response

ListOfEndpointResponse: TypeAlias = list[
    "capo_pinpoint.types.endpoint_response.EndpointResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfEndpointResponse:
    import capo_pinpoint.types.endpoint_response

    out: ListOfEndpointResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.endpoint_response._deserialize_json(item))
    return out
