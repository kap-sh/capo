"""Generated from Smithy shape ``com.amazonaws.apiportal#CreateProductPageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apiportal.types.display_content
    import capo_apiportal.types.product_id
    import capo_apiportal.types.tags


class CreateProductPageRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    display_content: "capo_apiportal.types.display_content.DisplayContent"
    """The title and body of the page."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def serialize_json(value: CreateProductPageRequest) -> dict:
    out: dict = {}
    import capo_apiportal.types.display_content

    out["displayContent"] = capo_apiportal.types.display_content.serialize_json(
        value["display_content"]
    )
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateProductPageRequest:
    out: CreateProductPageRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("displayContent") is not None:
        import capo_apiportal.types.display_content

        out["display_content"] = capo_apiportal.types.display_content.deserialize_json(
            data["displayContent"]
        )
    else:
        raise DeserializationError("CreateProductPageRequest.display_content required")
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.deserialize_json(data["tags"])
    return out
