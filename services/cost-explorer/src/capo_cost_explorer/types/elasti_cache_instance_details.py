"""Generated from Smithy shape ``com.amazonaws.costexplorer#ElastiCacheInstanceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_boolean
    import capo_cost_explorer.types.generic_string


class ElastiCacheInstanceDetails(TypedDict, closed=True):
    family: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The instance family of the recommended reservation.</p>"""
    node_type: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The type of node that Amazon Web Services recommends.</p>"""
    region: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The Amazon Web Services Region of the recommended reservation.</p>"""
    product_description: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The description of the recommended reservation.</p>"""
    current_generation: "capo_cost_explorer.types.generic_boolean.GenericBoolean"
    """<p>Determines whether the recommendation is for a current generation instance.</p>"""
    size_flex_eligible: "capo_cost_explorer.types.generic_boolean.GenericBoolean"
    """<p>Determines whether the recommended reservation is size flexible.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ElastiCacheInstanceDetails:
    out: ElastiCacheInstanceDetails = {}  # type: ignore[typeddict-item]
    if data.get("Family") is not None:
        out["family"] = data["Family"]
    if data.get("NodeType") is not None:
        out["node_type"] = data["NodeType"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("ProductDescription") is not None:
        out["product_description"] = data["ProductDescription"]
    if data.get("CurrentGeneration") is not None:
        out["current_generation"] = data["CurrentGeneration"]
    else:
        out["current_generation"] = False
    if data.get("SizeFlexEligible") is not None:
        out["size_flex_eligible"] = data["SizeFlexEligible"]
    else:
        out["size_flex_eligible"] = False
    return out
