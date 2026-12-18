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
def serialize_json(value: UpdateProductRequest) -> dict:
    out: dict = {}
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "display_order" in value:
        import capo_apiportal.types.display_order

        out["displayOrder"] = capo_apiportal.types.display_order.serialize_json(
            value["display_order"]
        )
    if "api_selection_configuration" in value:
        import capo_apiportal.types.api_selection_configuration

        out["apiSelectionConfiguration"] = (
            capo_apiportal.types.api_selection_configuration.serialize_json(
                value["api_selection_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateProductRequest:
    out: UpdateProductRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("displayOrder") is not None:
        import capo_apiportal.types.display_order

        out["display_order"] = capo_apiportal.types.display_order.deserialize_json(
            data["displayOrder"]
        )
    if data.get("apiSelectionConfiguration") is not None:
        import capo_apiportal.types.api_selection_configuration

        out["api_selection_configuration"] = (
            capo_apiportal.types.api_selection_configuration.deserialize_json(
                data["apiSelectionConfiguration"]
            )
        )
    return out
