"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class SavingsPlansDetails(TypedDict, closed=True):
    region: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>A collection of Amazon Web Services resources in a geographic area. Each Amazon Web Services Region is isolated and independent of the other Regions.</p>"""
    instance_family: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>A group of instance types that Savings Plans applies to.</p>"""
    offering_id: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The unique ID that's used to distinguish Savings Plans from one another.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SavingsPlansDetails:
    out: SavingsPlansDetails = {}  # type: ignore[typeddict-item]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("InstanceFamily") is not None:
        out["instance_family"] = data["InstanceFamily"]
    if data.get("OfferingId") is not None:
        out["offering_id"] = data["OfferingId"]
    return out
