"""Generated from Smithy shape ``com.amazonaws.apiportal#CreateProductApiPageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.api_page_display_content
    import capo_apiportal.types.managed_api_id
    import capo_apiportal.types.product_id
    import capo_apiportal.types.tags
    import capo_apiportal.types.try_it_state


class CreateProductApiPageRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId"
    """The Managed API this page documents. It must already be associated with the product, and the page's API identifier is taken from the Managed API rather than supplied by the caller."""
    display_content: NotRequired[
        "capo_apiportal.types.api_page_display_content.ApiPageDisplayContent"
    ]
    try_it_state: NotRequired["capo_apiportal.types.try_it_state.TryItState"]
    """Whether readers can call the API from the page with Try-It. Defaults to `DISABLED`. To enable it, the page's API URL must use HTTPS on a domain that supports Try-It."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def serialize_json(value: CreateProductApiPageRequest) -> dict:
    out: dict = {}
    out["managedApiId"] = value["managed_api_id"]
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
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateProductApiPageRequest:
    out: CreateProductApiPageRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("managedApiId") is not None:
        out["managed_api_id"] = data["managedApiId"]
    else:
        out["managed_api_id"] = ""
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
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.deserialize_json(data["tags"])
    return out
