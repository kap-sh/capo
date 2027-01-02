"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#NegateReservedInstanceAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.uuid


class NegateReservedInstanceAction(TypedDict, closed=True):
    reserved_instances_id: NotRequired["capo_bcm_pricing_calculator.types.uuid.Uuid"]
    """<p> The ID of the Reserved Instance to remove. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: NegateReservedInstanceAction) -> dict:
    out: dict = {}
    if "reserved_instances_id" in value:
        out["reservedInstancesId"] = value["reserved_instances_id"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> NegateReservedInstanceAction:
    out: NegateReservedInstanceAction = {}  # type: ignore[typeddict-item]
    if data.get("reservedInstancesId") is not None:
        out["reserved_instances_id"] = data["reservedInstancesId"]
    return out
