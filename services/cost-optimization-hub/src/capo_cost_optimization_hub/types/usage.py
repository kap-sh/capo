"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#Usage``."""

from typing_extensions import NotRequired, TypedDict


class Usage(TypedDict, closed=True):
    usage_type: NotRequired["str"]
    """<p>The usage type.</p>"""
    usage_amount: NotRequired["float"]
    """<p>The usage amount.</p>"""
    operation: NotRequired["str"]
    """<p>The operation value.</p>"""
    product_code: NotRequired["str"]
    """<p>The product code.</p>"""
    unit: NotRequired["str"]
    """<p>The usage unit.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Usage:
    out: Usage = {}  # type: ignore[typeddict-item]
    if data.get("usageType") is not None:
        out["usage_type"] = data["usageType"]
    if data.get("usageAmount") is not None:
        out["usage_amount"] = float(data["usageAmount"])
    if data.get("operation") is not None:
        out["operation"] = data["operation"]
    if data.get("productCode") is not None:
        out["product_code"] = data["productCode"]
    if data.get("unit") is not None:
        out["unit"] = data["unit"]
    return out
