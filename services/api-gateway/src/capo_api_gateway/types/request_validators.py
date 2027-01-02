"""Generated from Smithy shape ``com.amazonaws.apigateway#RequestValidators``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_request_validator
    import capo_api_gateway.types.string


class RequestValidators(TypedDict, closed=True):
    items: NotRequired[
        "capo_api_gateway.types.list_of_request_validator.ListOfRequestValidator"
    ]
    """<p>The current page of elements from this collection.</p>"""
    position: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The current pagination position in the paged result set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RequestValidators:
    out: RequestValidators = {}  # type: ignore[typeddict-item]
    if data.get("item") is not None:
        import capo_api_gateway.types.list_of_request_validator

        out["items"] = (
            capo_api_gateway.types.list_of_request_validator._deserialize_json(
                data["item"]
            )
        )
    if data.get("position") is not None:
        out["position"] = data["position"]
    return out
