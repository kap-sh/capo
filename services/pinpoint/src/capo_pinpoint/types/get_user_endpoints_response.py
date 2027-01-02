"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetUserEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.endpoints_response


class GetUserEndpointsResponse(TypedDict, closed=True):
    endpoints_response: NotRequired[
        "capo_pinpoint.types.endpoints_response.EndpointsResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUserEndpointsResponse:
    out: GetUserEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EndpointsResponse") is not None:
        import capo_pinpoint.types.endpoints_response

        out["endpoints_response"] = (
            capo_pinpoint.types.endpoints_response._deserialize_json(
                data["EndpointsResponse"]
            )
        )
    return out
