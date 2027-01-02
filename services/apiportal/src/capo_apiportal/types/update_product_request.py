"""Generated from Smithy shape ``com.amazonaws.apiportal#UpdateProductRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.api_selection_configuration
    import capo_apiportal.types.display_order
    import capo_apiportal.types.product_description
    import capo_apiportal.types.product_id
    import capo_apiportal.types.product_name


class UpdateProductRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    display_name: NotRequired["capo_apiportal.types.product_name.ProductName"]
    """The new name of the product. Omit it to keep the current name."""
    description: NotRequired[
        "capo_apiportal.types.product_description.ProductDescription"
    ]
    """The new description of the product. Omit it to keep the current description."""
    display_order: NotRequired["capo_apiportal.types.display_order.DisplayOrder"]
    """The new page order. Omit it to keep the current order."""
    api_selection_configuration: NotRequired[
        "capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration"
    ]
    """The new API selection settings. The selection mode must match the mode the product was created with. Omit it to keep the current settings."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateProductRequest) -> dict:
    out: dict = {}
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "display_order" in value:
        import capo_apiportal.types.display_order

        out["displayOrder"] = capo_apiportal.types.display_order._serialize_json(
            value["display_order"]
        )
    if "api_selection_configuration" in value:
        import capo_apiportal.types.api_selection_configuration

        out["apiSelectionConfiguration"] = (
            capo_apiportal.types.api_selection_configuration._serialize_json(
                value["api_selection_configuration"]
            )
        )
    return out
