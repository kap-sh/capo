"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#PlanArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.plan_arn

PlanArnList: TypeAlias = list["capo_arc_region_switch.types.plan_arn.PlanArn"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PlanArnList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PlanArnList) -> list:
    return list(value)
