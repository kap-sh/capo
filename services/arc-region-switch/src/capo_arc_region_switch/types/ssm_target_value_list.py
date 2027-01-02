"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#SsmTargetValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.ssm_target_value

SsmTargetValueList: TypeAlias = list[
    "capo_arc_region_switch.types.ssm_target_value.SsmTargetValue"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SsmTargetValueList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> SsmTargetValueList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SsmTargetValueList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> SsmTargetValueList:
    return [item for item in data if item is not None]
