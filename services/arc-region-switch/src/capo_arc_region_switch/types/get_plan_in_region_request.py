"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#GetPlanInRegionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_arc_region_switch.types.plan_arn


class GetPlanInRegionRequest(TypedDict, closed=True):
    arn: "capo_arc_region_switch.types.plan_arn.PlanArn"
    """<p>The Amazon Resource Name (ARN) of the plan in Region.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetPlanInRegionRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetPlanInRegionRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
