"""Generated from Smithy shape ``com.amazonaws.apigateway#Resources``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_resource
    import capo_api_gateway.types.string


class Resources(TypedDict, closed=True):
    items: NotRequired["capo_api_gateway.types.list_of_resource.ListOfResource"]
    """<p>The current page of elements from this collection.</p>"""
    position: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The current pagination position in the paged result set.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: Resources) -> dict:
    out: dict = {}
    if "items" in value:
        import capo_api_gateway.types.list_of_resource

        out["item"] = capo_api_gateway.types.list_of_resource.serialize_json(
            value["items"]
        )
    return out


def deserialize_json(data: dict) -> Resources:
    out: Resources = {}  # type: ignore[typeddict-item]
    if data.get("item") is not None:
        import capo_api_gateway.types.list_of_resource

        out["items"] = capo_api_gateway.types.list_of_resource.deserialize_json(
            data["item"]
        )
    if data.get("position") is not None:
        out["position"] = data["position"]
    return out
