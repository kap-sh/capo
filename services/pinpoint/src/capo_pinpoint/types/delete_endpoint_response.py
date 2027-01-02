"""Generated from Smithy shape ``com.amazonaws.pinpoint#DeleteEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.endpoint_response


class DeleteEndpointResponse(TypedDict, closed=True):
    endpoint_response: NotRequired[
        "capo_pinpoint.types.endpoint_response.EndpointResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteEndpointResponse:
    out: DeleteEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("EndpointResponse") is not None:
        import capo_pinpoint.types.endpoint_response

        out["endpoint_response"] = (
            capo_pinpoint.types.endpoint_response._deserialize_json(
                data["EndpointResponse"]
            )
        )
    return out
