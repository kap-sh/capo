"""Generated from Smithy shape ``com.amazonaws.apiportal#CreateProductRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.api_selection_configuration
    import capo_apiportal.types.product_description
    import capo_apiportal.types.product_name
    import capo_apiportal.types.tags


class CreateProductRequest(TypedDict, closed=True):
    display_name: "capo_apiportal.types.product_name.ProductName"
    """The name of the product, from 1 to 255 characters."""
    description: NotRequired[
        "capo_apiportal.types.product_description.ProductDescription"
    ]
    """A description of the product, up to 1024 characters."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]
    api_selection_configuration: NotRequired[
        "capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration"
    ]
    """How Managed APIs are selected for the product. The selection mode can't be changed after the product is created."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateProductRequest) -> dict:
    out: dict = {}
    out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags._serialize_json(value["tags"])
    if "api_selection_configuration" in value:
        import capo_apiportal.types.api_selection_configuration

        out["apiSelectionConfiguration"] = (
            capo_apiportal.types.api_selection_configuration._serialize_json(
                value["api_selection_configuration"]
            )
        )
    return out
