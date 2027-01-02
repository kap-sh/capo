"""Generated from Smithy shape ``com.amazonaws.guardduty#ProductCode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class ProductCode(TypedDict, closed=True):
    code: NotRequired["capo_guardduty.types.string.String"]
    """<p>The product code information.</p>"""
    product_type: NotRequired["capo_guardduty.types.string.String"]
    """<p>The product code type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProductCode:
    out: ProductCode = {}  # type: ignore[typeddict-item]
    if data.get("productCodeId") is not None:
        out["code"] = data["productCodeId"]
    if data.get("productCodeType") is not None:
        out["product_type"] = data["productCodeType"]
    return out
