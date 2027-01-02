"""Generated from Smithy shape ``com.amazonaws.inspector2#ComputePlatform``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.platform_version
    import capo_inspector2.types.product
    import capo_inspector2.types.vendor


class ComputePlatform(TypedDict, closed=True):
    vendor: NotRequired["capo_inspector2.types.vendor.Vendor"]
    """<p>The compute platform vendor.</p>"""
    product: NotRequired["capo_inspector2.types.product.Product"]
    """<p>The compute platform product.</p>"""
    version: NotRequired["capo_inspector2.types.platform_version.PlatformVersion"]
    """<p>The compute platform version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComputePlatform) -> dict:
    out: dict = {}
    if "vendor" in value:
        out["vendor"] = value["vendor"]
    if "product" in value:
        out["product"] = value["product"]
    if "version" in value:
        out["version"] = value["version"]
    return out
