"""Generated from Smithy shape ``com.amazonaws.apiportal#GetProductPageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.display_content
    import capo_apiportal.types.product_page_arn
    import capo_apiportal.types.product_page_id
    import capo_apiportal.types.tags


class GetProductPageResponse(TypedDict, closed=True):
    product_page_id: "capo_apiportal.types.product_page_id.ProductPageId"
    """The identifier of the product page."""
    product_page_arn: "capo_apiportal.types.product_page_arn.ProductPageArn"
    """The ARN of the product page."""
    display_content: "capo_apiportal.types.display_content.DisplayContent"
    """The title and body of the page."""
    updated_at: "datetime.datetime"
    """When the resource was last updated."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def serialize_json(value: GetProductPageResponse) -> dict:
    out: dict = {}
    out["productPageId"] = value["product_page_id"]
    out["productPageArn"] = value["product_page_arn"]
    import capo_apiportal.types.display_content

    out["displayContent"] = capo_apiportal.types.display_content.serialize_json(
        value["display_content"]
    )
    import capo_apiportal.types._prelude.timestamp

    out["updatedAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
        value["updated_at"]
    )
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> GetProductPageResponse:
    out: GetProductPageResponse = {}  # type: ignore[typeddict-item]
    if data.get("productPageId") is not None:
        out["product_page_id"] = data["productPageId"]
    else:
        out["product_page_id"] = ""
    if data.get("productPageArn") is not None:
        out["product_page_arn"] = data["productPageArn"]
    else:
        out["product_page_arn"] = ""
    if data.get("displayContent") is not None:
        import capo_apiportal.types.display_content

        out["display_content"] = capo_apiportal.types.display_content.deserialize_json(
            data["displayContent"]
        )
    else:
        raise DeserializationError("GetProductPageResponse.display_content required")
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.deserialize_json(data["tags"])
    return out
