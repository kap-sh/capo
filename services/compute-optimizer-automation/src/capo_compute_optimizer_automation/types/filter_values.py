"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#FilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.filter_value

FilterValues: TypeAlias = list[
    "capo_compute_optimizer_automation.types.filter_value.FilterValue"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterValues) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterValues) -> list:
    return list(value)
