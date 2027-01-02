"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ExportableAutoScalingGroupFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.exportable_auto_scaling_group_field

ExportableAutoScalingGroupFields: TypeAlias = list[
    "capo_compute_optimizer.types.exportable_auto_scaling_group_field.ExportableAutoScalingGroupField"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExportableAutoScalingGroupFields) -> list:
    import capo_compute_optimizer.types.exportable_auto_scaling_group_field

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.exportable_auto_scaling_group_field._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExportableAutoScalingGroupFields) -> list:
    import capo_compute_optimizer.types.exportable_auto_scaling_group_field

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.exportable_auto_scaling_group_field._serialize_cbor(
                item
            )
        )
    return out
