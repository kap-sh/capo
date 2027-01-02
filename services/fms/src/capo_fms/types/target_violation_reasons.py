"""Generated from Smithy shape ``com.amazonaws.fms#TargetViolationReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.target_violation_reason

TargetViolationReasons: TypeAlias = list[
    "capo_fms.types.target_violation_reason.TargetViolationReason"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TargetViolationReasons:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TargetViolationReasons:
    return [item for item in data if item is not None]
