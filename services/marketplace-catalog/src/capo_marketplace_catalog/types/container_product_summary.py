"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ContainerProductSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.container_product_title_string
    import capo_marketplace_catalog.types.container_product_visibility_string


class ContainerProductSummary(TypedDict, closed=True):
    product_title: NotRequired[
        "capo_marketplace_catalog.types.container_product_title_string.ContainerProductTitleString"
    ]
    """<p>The title of the container product.</p>"""
    visibility: NotRequired[
        "capo_marketplace_catalog.types.container_product_visibility_string.ContainerProductVisibilityString"
    ]
    """<p>The lifecycle of the product.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContainerProductSummary:
    out: ContainerProductSummary = {}  # type: ignore[typeddict-item]
    if data.get("ProductTitle") is not None:
        out["product_title"] = data["ProductTitle"]
    if data.get("Visibility") is not None:
        import capo_marketplace_catalog.types.container_product_visibility_string

        out["visibility"] = (
            capo_marketplace_catalog.types.container_product_visibility_string._deserialize_json(
                data["Visibility"]
            )
        )
    return out
