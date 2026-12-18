"""Generated from Smithy shape ``com.amazonaws.apiportal#UpdateProductApiPageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.api_page_display_content
    import capo_apiportal.types.product_api_page_id
    import capo_apiportal.types.product_id
    import capo_apiportal.types.try_it_state


class UpdateProductApiPageRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    product_api_page_id: "capo_apiportal.types.product_api_page_id.ProductApiPageId"
    """The identifier of the API page."""
    display_content: NotRequired[
        "capo_apiportal.types.api_page_display_content.ApiPageDisplayContent"
    ]
    try_it_state: NotRequired["capo_apiportal.types.try_it_state.TryItState"]
    """The new Try-It setting. Omit it to keep the current setting. To enable it, the page's API URL must use HTTPS on a domain that supports Try-It."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateProductApiPageRequest) -> dict:
    out: dict = {}
    if "display_content" in value:
        import capo_apiportal.types.api_page_display_content

        out["displayContent"] = (
            capo_apiportal.types.api_page_display_content.serialize_json(
                value["display_content"]
            )
        )
    if "try_it_state" in value:
        import capo_apiportal.types.try_it_state

        out["tryItState"] = capo_apiportal.types.try_it_state.serialize_json(
            value["try_it_state"]
        )
    return out


def deserialize_json(data: dict) -> UpdateProductApiPageRequest:
    out: UpdateProductApiPageRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("productApiPageId") is not None:
        out["product_api_page_id"] = data["productApiPageId"]
    else:
        out["product_api_page_id"] = ""
    if data.get("displayContent") is not None:
        import capo_apiportal.types.api_page_display_content

        out["display_content"] = (
            capo_apiportal.types.api_page_display_content.deserialize_json(
                data["displayContent"]
            )
        )
    if data.get("tryItState") is not None:
        import capo_apiportal.types.try_it_state

        out["try_it_state"] = capo_apiportal.types.try_it_state.deserialize_json(
            data["tryItState"]
        )
    return out
