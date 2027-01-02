"""Generated from Smithy shape ``com.amazonaws.drs#ProductCode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.product_code_id
    import capo_drs.types.product_code_mode


class ProductCode(TypedDict, closed=True):
    product_code_id: NotRequired["capo_drs.types.product_code_id.ProductCodeId"]
    """<p>Id of a product code associated with a volume.</p>"""
    product_code_mode: NotRequired["capo_drs.types.product_code_mode.ProductCodeMode"]
    """<p>Mode of a product code associated with a volume.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProductCode:
    out: ProductCode = {}  # type: ignore[typeddict-item]
    if data.get("productCodeId") is not None:
        out["product_code_id"] = data["productCodeId"]
    if data.get("productCodeMode") is not None:
        out["product_code_mode"] = data["productCodeMode"]
    return out
