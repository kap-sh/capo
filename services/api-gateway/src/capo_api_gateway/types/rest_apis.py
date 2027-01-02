"""Generated from Smithy shape ``com.amazonaws.apigateway#RestApis``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_rest_api
    import capo_api_gateway.types.string


class RestApis(TypedDict, closed=True):
    items: NotRequired["capo_api_gateway.types.list_of_rest_api.ListOfRestApi"]
    """<p>The current page of elements from this collection.</p>"""
    position: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The current pagination position in the paged result set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RestApis:
    out: RestApis = {}  # type: ignore[typeddict-item]
    if data.get("item") is not None:
        import capo_api_gateway.types.list_of_rest_api

        out["items"] = capo_api_gateway.types.list_of_rest_api._deserialize_json(
            data["item"]
        )
    if data.get("position") is not None:
        out["position"] = data["position"]
    return out
