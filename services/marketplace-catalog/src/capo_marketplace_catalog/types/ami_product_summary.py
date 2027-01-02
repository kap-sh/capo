"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#AmiProductSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.ami_product_title_string
    import capo_marketplace_catalog.types.ami_product_visibility_string


class AmiProductSummary(TypedDict, closed=True):
    product_title: NotRequired[
        "capo_marketplace_catalog.types.ami_product_title_string.AmiProductTitleString"
    ]
    """<p>The title of the AMI product.</p>"""
    visibility: NotRequired[
        "capo_marketplace_catalog.types.ami_product_visibility_string.AmiProductVisibilityString"
    ]
    """<p>The lifecycle of the AMI product.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AmiProductSummary:
    out: AmiProductSummary = {}  # type: ignore[typeddict-item]
    if data.get("ProductTitle") is not None:
        out["product_title"] = data["ProductTitle"]
    if data.get("Visibility") is not None:
        import capo_marketplace_catalog.types.ami_product_visibility_string

        out["visibility"] = (
            capo_marketplace_catalog.types.ami_product_visibility_string._deserialize_json(
                data["Visibility"]
            )
        )
    return out
