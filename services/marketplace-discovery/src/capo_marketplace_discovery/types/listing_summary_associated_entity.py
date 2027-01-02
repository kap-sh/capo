"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingSummaryAssociatedEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.product_information


class ListingSummaryAssociatedEntity(TypedDict, closed=True):
    product: NotRequired[
        "capo_marketplace_discovery.types.product_information.ProductInformation"
    ]
    """<p>Information about the associated product.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListingSummaryAssociatedEntity:
    out: ListingSummaryAssociatedEntity = {}  # type: ignore[typeddict-item]
    if data.get("product") is not None:
        import capo_marketplace_discovery.types.product_information

        out["product"] = (
            capo_marketplace_discovery.types.product_information._deserialize_json(
                data["product"]
            )
        )
    return out
