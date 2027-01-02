"""Generated from Smithy shape ``com.amazonaws.eks#MarketplaceInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class MarketplaceInformation(TypedDict, closed=True):
    product_id: NotRequired["capo_eks.types.string.String"]
    """<p>The product ID from the Amazon Web Services Marketplace.</p>"""
    product_url: NotRequired["capo_eks.types.string.String"]
    """<p>The product URL from the Amazon Web Services Marketplace.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MarketplaceInformation:
    out: MarketplaceInformation = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    if data.get("productUrl") is not None:
        out["product_url"] = data["productUrl"]
    return out
