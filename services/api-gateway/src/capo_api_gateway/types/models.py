"""Generated from Smithy shape ``com.amazonaws.apigateway#Models``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_model
    import capo_api_gateway.types.string


class Models(TypedDict, closed=True):
    items: NotRequired["capo_api_gateway.types.list_of_model.ListOfModel"]
    """<p>The current page of elements from this collection.</p>"""
    position: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The current pagination position in the paged result set.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: Models) -> dict:
    out: dict = {}
    if "items" in value:
        import capo_api_gateway.types.list_of_model

        out["item"] = capo_api_gateway.types.list_of_model.serialize_json(
            value["items"]
        )
    return out


def deserialize_json(data: dict) -> Models:
    out: Models = {}  # type: ignore[typeddict-item]
    if data.get("item") is not None:
        import capo_api_gateway.types.list_of_model

        out["items"] = capo_api_gateway.types.list_of_model.deserialize_json(
            data["item"]
        )
    if data.get("position") is not None:
        out["position"] = data["position"]
    return out
