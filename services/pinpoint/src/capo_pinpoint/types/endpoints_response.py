"""Generated from Smithy shape ``com.amazonaws.pinpoint#EndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.list_of_endpoint_response


class EndpointsResponse(TypedDict, closed=True):
    item: NotRequired[
        "capo_pinpoint.types.list_of_endpoint_response.ListOfEndpointResponse"
    ]
    """<p>An array of responses, one for each endpoint that's associated with the user ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EndpointsResponse:
    out: EndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Item") is not None:
        import capo_pinpoint.types.list_of_endpoint_response

        out["item"] = capo_pinpoint.types.list_of_endpoint_response._deserialize_json(
            data["Item"]
        )
    return out
