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
def _serialize_json(value: CreateProductApiPageRequest) -> dict:
    out: dict = {}
    out["managedApiId"] = value["managed_api_id"]
    if "display_content" in value:
        import capo_apiportal.types.api_page_display_content

        out["displayContent"] = (
            capo_apiportal.types.api_page_display_content._serialize_json(
                value["display_content"]
            )
        )
    if "try_it_state" in value:
        import capo_apiportal.types.try_it_state

        out["tryItState"] = capo_apiportal.types.try_it_state._serialize_json(
            value["try_it_state"]
        )
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags._serialize_json(value["tags"])
    return out
